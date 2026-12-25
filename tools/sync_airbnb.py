#!/usr/bin/env python3
"""Reescreve disponibilidade.json do site da Domus a partir do calendário do Airbnb.

Regra (Pedro, 15/12/2026): o preço do site é sempre o mesmo do Airbnb (preço por noite do anfitrião,
antes de taxas e descontos do Airbnb). As noites reservadas ou bloqueadas no Airbnb aparecem como
"reservado" no site. Datas que o Airbnb ainda não abriu (janela de 6 meses) não aparecem no site.

Entrada: arquivo de faixas exportado do multicalendar (ver SKILL domus-preco-sync), uma faixa por linha:
    AAAA-MM-DD>AAAA-MM-DD=preco|minimo|I
    preco vazio  = noite reservada (hóspede)
    I            = indisponível (bloqueio, antecedência ou janela fechada)
Uso:
    python3 tools/sync_airbnb.py faixas.txt [--hoje AAAA-MM-DD]   (grava disponibilidade.json ao lado)
"""
import json, sys, datetime as dt, pathlib

D = dt.date.fromisoformat
ROOT = pathlib.Path(__file__).resolve().parent.parent
MIN_PADRAO = 2          # "Estadia de 2 a 30 noites" no Airbnb
JANELA_ANTECEDENCIA = 3 # de hoje a hoje+2, "I" pode ser só antecedência mínima (a noite segue livre no site)


def ler_reservados(path):
    """Noites que o disponibilidade.json atual já mostra como reservadas."""
    if not path.exists():
        return set()
    noites = set()
    for r in json.loads(path.read_text()).get('reservado', []):
        d = D(r['de'])
        while d <= D(r['ate']):
            noites.add(d)
            d += dt.timedelta(days=1)
    return noites


def ler(path):
    dias = {}
    for ln in pathlib.Path(path).read_text().split():
        rng, val = ln.split('=')
        a, b = map(D, rng.split('>'))
        preco, mn, ind = (val.split('|') + ['', '', ''])[:3]
        d = a
        while d <= b:
            dias[d] = {'preco': int(preco.replace('.', '')) if preco else None,
                       'min': int(mn) if mn else None, 'ind': ind == 'I'}
            d += dt.timedelta(days=1)
    return dict(sorted(dias.items()))


def montar(dias, hoje, ja_reservado=frozenset()):
    # Perto de hoje o Airbnb escreve "I" tanto na antecedência quanto num bloqueio (ex.: locação particular).
    # O que separa os dois é o arquivo anterior: noite que já estava reservada e segue "I" continua reservada.
    ks = list(dias)
    # janela fechada: indisponíveis seguidos até o fim do arquivo
    fim = ks[-1]
    while dias[fim]['ind']:
        fim -= dt.timedelta(days=1)
    ks = [k for k in ks if k <= fim]
    # mínimo: vale no dia marcado; nas faixas de Réveillon (>= 11 mil) vale o maior da faixa inteira
    for k in ks:
        if dias[k]['min'] is None:
            dias[k]['min'] = MIN_PADRAO
    i = 0
    while i < len(ks):
        j = i
        p = dias[ks[i]]['preco']
        while j + 1 < len(ks) and dias[ks[j + 1]]['preco'] == p and p:
            j += 1
        if p and p >= 11000:
            mx = max(dias[ks[x]]['min'] for x in range(i, j + 1))
            for x in range(i, j + 1):
                dias[ks[x]]['min'] = mx
        i = j + 1
    # períodos: dias seguidos com mesmo preço e mínimo
    periodos, reservado = [], []
    run = None
    for k in ks:
        n = dias[k]
        perto = k < hoje + dt.timedelta(days=JANELA_ANTECEDENCIA)
        livre = n['preco'] and not (n['ind'] and (not perto or k in ja_reservado))
        if not livre:
            if reservado and D(reservado[-1]['ate']) == k - dt.timedelta(days=1):
                reservado[-1]['ate'] = k.isoformat()
            else:
                reservado.append({'de': k.isoformat(), 'ate': k.isoformat()})
        if n['preco']:
            chave = (n['preco'], n['min'])
            if run and run['_k'] == chave and D(run['ate']) == k - dt.timedelta(days=1):
                run['ate'] = k.isoformat()
            else:
                run = {'_k': chave, 'nome': nome(k, n['preco']), 'de': k.isoformat(), 'ate': k.isoformat(),
                       'noite': n['preco'], 'min': n['min']}
                periodos.append(run)
    for p in periodos:
        p.pop('_k')
    return fim, periodos, reservado


def nome(d, preco):
    if (d.month == 12 and d.day >= 27) or (d.month == 1 and d.day <= 6 and preco >= 11000):
        return 'reveillon'
    if d.month == 12 and 20 <= d.day <= 26:
        return 'feriado'
    if preco >= 8000:
        return 'alta'
    return 'baixa'


def main():
    src = sys.argv[1]
    hoje = D(sys.argv[sys.argv.index('--hoje') + 1]) if '--hoje' in sys.argv else dt.date.today()
    dias = ler(src)
    dst = ROOT / 'disponibilidade.json'
    ja_reservado = ler_reservados(dst)
    fim, periodos, reservado = montar(dias, hoje, ja_reservado)
    duvida = [k.isoformat() for k, n in dias.items() if n['ind'] and n['preco'] and k not in ja_reservado
              and k < hoje + dt.timedelta(days=JANELA_ANTECEDENCIA)]
    out = {
        'atualizado': hoje.isoformat(),
        'fonte': 'Calendário do Airbnb (multicalendar do anfitrião), mesmo preço por noite',
        'observacao': "Valores por noite, casa inteira, em reais, iguais ao Airbnb. 'reservado' = noites ocupadas ou bloqueadas. Gerado por tools/sync_airbnb.py; não editar à mão.",
        'fim': fim.isoformat(),
        'padrao': {'nome': 'baixa', 'semana': periodos[-1]['noite'], 'fimdesemana': periodos[-1]['noite'], 'min': MIN_PADRAO},
        'periodos': periodos,
        'reservado': reservado,
    }
    antigo = dst.read_text() if dst.exists() else ''
    novo = json.dumps(out, ensure_ascii=False, indent=1) + '\n'
    dst.write_text(novo)
    # faixa de preço que o Google lê (schema.org) nas 3 línguas
    import re
    lo, hi = min(p['noite'] for p in periodos), max(p['noite'] for p in periodos)
    br = lambda n: f'{n:,}'.replace(',', '.')
    for f in ['index.html', 'es/index.html', 'en/index.html']:
        fp = ROOT / f
        s = fp.read_text()
        s2 = re.sub(r'"priceRange":"[^"]*"', f'"priceRange":"R$ {br(lo)} – R$ {br(hi)} por noite"', s)
        if s2 != s:
            fp.write_text(s2)
    print('fim', fim, '| períodos', len(periodos), '| reservado', len(reservado), '| mudou' if novo != antigo else '| igual')
    if duvida:
        print('indisponíveis no Airbnb e livres no site (antecedência?); se for bloqueio novo, conferir:', ', '.join(duvida))


if __name__ == '__main__':
    main()
