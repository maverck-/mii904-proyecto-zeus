#!/usr/bin/env python3
"""Comprueba el contenido portable, la pauta y las fuentes compartidas."""
from pathlib import Path
from decimal import Decimal, ROUND_CEILING
import hashlib
import json
import re
import sys
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]
errors = []

def check(ok, message):
    if not ok:
        errors.append(message)

def src(name):
    """Material de construcción de etapa 2: se mantiene en local/, fuera del repositorio compartido."""
    path = root/name
    return path if path.exists() else root/'local'/name

paths = [p for p in root.rglob('*') if p.is_file() and not ({'.git', 'build', 'local'} & set(p.relative_to(root).parts))]
allowed_images = {Path('typst/recursos/logo-pucv-blanco.png')}  # logo de la portada del documento de respaldo
for path in paths:
    relative = path.relative_to(root)
    check(path.suffix.lower() not in {'.png', '.jpg', '.jpeg', '.webp', '.html', '.mp4'} or relative in allowed_images, f'Revisar inclusión no prevista: {relative}')
    if path.suffix not in {'.md', '.typ', '.json'}:
        continue
    text = path.read_text()
    check(not re.search(r'/Users/|[A-Za-z]:\\Users\\', text), f'Ruta personal en {relative}')
    check(not re.search(r'\+56\s*9|[\w.+-]+@gmail\.com|codex-clipboard-|whatsapp', text, re.I), f'Contacto o material privado en {relative}')
    if path.suffix == '.md':
        if relative.parts[0] != 'transcripciones':
            check('\u2014' not in text, f'Revisar puntuación en {relative}')
        for m in re.finditer(r'\]\((?:<([^>]+)>|([^()]+))\)', text):
            target = m.group(1) or m.group(2)
            if re.match(r'[a-zA-Z]+://', target) or target.startswith('#'):
                continue
            target = target.split('#', 1)[0]
            check(not Path(target).is_absolute() and (path.parent/target).exists(), f'Enlace local inválido en {relative}: {target}')

weights = []
for line in (root/'insumos/pauta.md').read_text().splitlines():
    if line.startswith('|'):
        cells = [x.strip() for x in line.strip('|').split('|')]
        if len(cells) > 1 and re.fullmatch(r'\d+%', cells[1]):
            weights.append(int(cells[1].strip('%')))
check(len(weights) == 8 and sum(weights) == 100, 'La pauta debe conservar ocho criterios y 100%.')

source = root/'insumos/enunciado-zeus-etapa1.pdf'
expected = re.search(r'`([0-9a-f]{64})`', (root/'insumos/README.md').read_text()).group(1)
check(hashlib.sha256(source.read_bytes()).hexdigest() == expected, 'El enunciado no coincide con el hash registrado.')

presentations = 0
presentation_sessions = set()
for line in (root/'insumos/presentaciones/README.md').read_text().splitlines():
    if not line.startswith('|'):
        continue
    cells = [x.strip() for x in line.strip('|').split('|')]
    if len(cells) != 4 or not re.fullmatch(r'0[3-9]|10', cells[0]):
        continue
    check(cells[0] not in presentation_sessions, f'Sesión docente duplicada: {cells[0]}')
    presentation_sessions.add(cells[0])
    check(cells[2].isdigit() and int(cells[2]) > 0, f'Cantidad de páginas inválida: {cells[0]}')
    match = re.search(r'\]\(([^)]+)\)', cells[1])
    check(match is not None, f'Falta enlace de presentación: {cells[0]}')
    if match is None:
        continue
    path = root/'insumos/presentaciones'/match.group(1)
    check(path.is_file(), f'Falta presentación: {path.name}')
    if path.is_file():
        check(path.read_bytes().startswith(b'%PDF-'), f'Archivo no es PDF: {path.name}')
        check(hashlib.sha256(path.read_bytes()).hexdigest() == cells[3].strip('`'), f'Hash de presentación distinto: {path.name}')
    presentations += 1
check(presentations == 8 and presentation_sessions == {f'{n:02d}' for n in range(3,11)},
      'Se esperan ocho presentaciones docentes distintas, 03 a 10.')

transcripts = 0
segments = 0
transcript_names = set()
for line in (root/'transcripciones/README.md').read_text().splitlines():
    if not line.startswith('|'):
        continue
    cells = [x.strip() for x in line.strip('|').split('|')]
    if len(cells) != 6 or not re.fullmatch(r'\d+', cells[3]):
        continue
    name = re.search(r'\]\(([^)]+)\)', cells[2]).group(1)
    path = root/'transcripciones'/name
    check(name not in transcript_names, f'Transcripción duplicada en índice: {name}')
    transcript_names.add(name)
    check(path.is_file(), f'Falta transcripción: {name}')
    if not path.is_file():
        continue
    stamps = re.findall(r'^\[([\d:]+)\]', path.read_text(), re.M)
    check(bool(stamps) and len(stamps) == int(cells[3]) and stamps[-1] == cells[4], f'Segmentos o tiempo final cambiaron: {name}')
    def seconds(stamp):
        total = 0
        for value in stamp.split(':'):
            total = total * 60 + int(value)
        return total
    times = [seconds(stamp) for stamp in stamps]
    check(all(a <= b for a, b in zip(times, times[1:])), f'Tiempos fuera de orden: {name}')
    digest = cells[5].strip('`')
    check(hashlib.sha256(path.read_bytes()).hexdigest() == digest, f'Hash de transcripción distinto: {name}')
    transcripts += 1
    segments += len(stamps)
expected_transcripts = {f'clase-{cls:02d}_parte-{part}.md' for cls in range(1, 5) for part in (1, 2)}
expected_transcripts.update(f'clase-{n:02d}_completa.md' for n in (6,7,8))
check(transcripts == 11 and transcript_names == expected_transcripts,
      'Se esperan once archivos: ocho partes de clases 1 a 4 y clases 6, 7 y 8 completas.')
for part, first in ((1, '0:00'), (2, '1:30:22')):
    path = root/'transcripciones'/f'clase-04_parte-{part}.md'
    if path.is_file():
        stamps = re.findall(r'^\[([\d:]+)\]', path.read_text(), re.M)
        check(bool(stamps) and stamps[0] == first, f'Inicio continuo de clase 4 alterado: parte {part}')
check(len(list((root/'trabajo').glob('[0-9][0-9]_*.md'))) == 7, 'Se esperan siete documentos de entregables.')

def rows(name):
    for line in src(name).read_text().splitlines():
        if line.startswith('|'):
            yield [cell.strip() for cell in line.strip('|').split('|')]

def number(value):
    return Decimal(value.replace('.', '').replace(',', '.'))

# Etapa 2: distinguir el presupuesto impuesto M6 de la propuesta de etapa 1.
stage2_inputs = {c[0]:number(c[2]) for c in rows('insumos/pauta_etapa2_desde_clase07.md')
                 if len(c)==4 and re.fullmatch(r'FIN-\d\d',c[0])}
stage2_outputs = {c[0]:number(c[2]) for c in rows('etapa-2/00_escenario_y_brechas.md')
                  if len(c)==4 and re.fullmatch(r'EVM-\d\d',c[0])}
check(set(stage2_inputs)=={'FIN-01','FIN-02','FIN-03','FIN-04'},
      'Faltan entradas financieras de la etapa 2.')
if len(stage2_inputs)==4:
    bac,pv,ev,ac = [stage2_inputs[f'FIN-{n:02d}'] for n in range(1,5)]
    check(bac > 0 and pv > 0 and ev > 0 and ac > 0, 'Entradas EVM deben ser positivas.')
    if min(bac,pv,ev,ac)>0:
        expected_stage2 = dict(zip((f'EVM-{n:02d}' for n in range(1,7)),
                                  (ev/ac,ev/pv,ev-ac,ev-pv,ac+bac-ev,bac/(ev/ac))))
        check(set(stage2_outputs)==set(expected_stage2), 'Faltan indicadores EVM de etapa 2.')
        for key,value in expected_stage2.items():
            tolerance = Decimal('0.00005') if key in {'EVM-01','EVM-02'} else Decimal('0.005')
            check(key in stage2_outputs and abs(stage2_outputs[key]-value)<=tolerance,
                  f'Cálculo EVM de etapa 2 incorrecto: {key}')

# Capturas recibidas: conservar fuente y comprobar tablas/rúbrica, no autenticar autoría.
stage2 = json.loads((root/'insumos/datos_etapa2.json').read_text())
official2 = stage2['fuente_oficial']
official_path2 = root/'insumos'/official2['archivo']
check(stage2['fuente_principal']==official2['archivo'] and official_path2.is_file(),
      'Falta el PDF oficial como fuente principal de etapa 2.')
if official_path2.is_file():
    official_bytes2 = official_path2.read_bytes()
    check(official_bytes2.startswith(b'%PDF-')
          and len(official_bytes2)==official2['bytes']
          and hashlib.sha256(official_bytes2).hexdigest()==official2['sha256'],
          'El PDF oficial difiere de la copia recibida registrada.')
check(official2['contraste_tablas']=={'finanzas':4,'calidad_flujo':6,'negocio':5,'rubrica':8,'decisiones':6,'diferencias':0},
      'Revisar resultado registrado del contraste con tablas del PDF oficial.')
capture = src('insumos/' + stage2['fuente']['archivo'])
check(capture.is_file(), 'Falta PPTX de capturas de pauta etapa 2.')
if capture.is_file():
    check(hashlib.sha256(capture.read_bytes()).hexdigest()==stage2['fuente']['sha256'],
          'Cambió la fuente de capturas de etapa 2.')
    with ZipFile(capture) as z:
        slide_count = sum(bool(re.fullmatch(r'ppt/slides/slide\d+\.xml',name)) for name in z.namelist())
        image_count = sum(name.startswith('ppt/media/') for name in z.namelist())
    check(slide_count==stage2['fuente']['laminas'] and image_count==stage2['fuente']['imagenes'],
          'Cantidad de láminas o imágenes de capturas distinta del registro.')
quality = {}
business = {}
stage2_weights = {}
for cells in rows('insumos/pauta_etapa2.md'):
    if len(cells)==4 and re.fullmatch(r'Q-\d\d',cells[0]):
        quality[cells[0]] = (number(re.search(r'[\d,]+',cells[2]).group()),
                             number(re.search(r'[\d,]+',cells[3]).group()))
    elif len(cells)==5 and re.fullmatch(r'B-\d\d',cells[0]):
        business[cells[0]] = tuple(number(re.search(r'[\d,]+',value).group()) for value in cells[2:5])
    elif len(cells)==2 and re.fullmatch(r'\d+%',cells[1]):
        stage2_weights[cells[0]] = int(cells[1].strip('%'))
def comparison_operator(cell):
    normalized = cell.replace('≤','<=').replace('≥','>=')
    match = re.search(r'<=|>=|<|>',normalized)
    return match.group() if match else 'meta'
quality_ops = {c[0]:comparison_operator(c[3]) for c in rows('insumos/pauta_etapa2.md')
               if len(c)==4 and re.fullmatch(r'Q-\d\d',c[0])}
business_ops = {c[0]:comparison_operator(c[4]) for c in rows('insumos/pauta_etapa2.md')
                if len(c)==5 and re.fullmatch(r'B-\d\d',c[0])}
check(quality_ops=={x['id']:x['operador'] for x in stage2['calidad_flujo']}
      and business_ops=={x['id']:x['operador'] for x in stage2['negocio']},
      'Los operadores de metas en la pauta no coinciden con los registrados del PDF.')
expected_quality = {x['id']:(Decimal(str(x['actual'])),Decimal(str(x['objetivo']))) for x in stage2['calidad_flujo']}
expected_business = {x['id']:tuple(Decimal(str(x[k])) for k in ('antes','actual','meta')) for x in stage2['negocio']}
expected_weights = {x['criterio']:x['peso_porcentaje'] for x in stage2['rubrica']}
check(len(quality)==6 and quality==expected_quality, 'Tabla de calidad/flujo etapa 2 no coincide con datos registrados.')
check(len(business)==5 and business==expected_business, 'Tabla de negocio etapa 2 no coincide con datos registrados.')
check(len(stage2_weights)==8 and sum(stage2_weights.values())==100 and stage2_weights==expected_weights,
      'Rúbrica etapa 2 debe conservar ocho criterios y pesos recibidos, total 100%.')
audit_weights = {c[0]:int(c[1].strip('%')) for c in rows('etapa-2/06_auditoria_y_pendientes.md')
                 if len(c)==4 and re.fullmatch(r'\d+%',c[1])}
check(audit_weights==expected_weights, 'Auditoría de etapa 2 no coincide con su rúbrica.')
sf = stage2['finanzas_mm_clp']
check(tuple(stage2_inputs.get(f'FIN-{n:02d}') for n in range(1,5)) ==
      tuple(Decimal(str(sf[k])) for k in ('BAC','PV','EV','AC')),
      'Entradas orales y capturas financieras de etapa 2 difieren.')
if min(Decimal(str(sf[k])) for k in ('BAC','PV','EV','AC'))>0:
    bac2,ev2,ac2,extra2 = (Decimal(str(sf[k])) for k in ('BAC','EV','AC','costo_propuesto_eventos_cache'))
    eac_recovered = ac2+bac2-ev2
    eac_continued = bac2/(ev2/ac2)
    expected_forecast = dict(zip((f'FC-{n:02d}' for n in range(1,5)),
                                (eac_recovered,eac_continued,eac_recovered+extra2,eac_continued+extra2)))
    forecast = {c[0]:number(c[2]) for c in rows('etapa-2/04_finanzas_y_beneficios.md')
                if len(c)==4 and re.fullmatch(r'FC-\d\d',c[0])}
    check(set(forecast)==set(expected_forecast), 'Faltan escenarios financieros de etapa 2.')
    for key,value in expected_forecast.items():
        check(key in forecast and abs(forecast[key]-value)<=Decimal('0.005'),
              f'Escenario financiero de etapa 2 incorrecto: {key}')
recovery_risks = {c[0].split(' / ')[0] for c in rows('etapa-2/02_riesgos_y_controles.md')
                  if len(c)==5 and re.fullmatch(r'REC-\d\d / P[12]',c[0])}
check(recovery_risks=={f'REC-{n:02d}' for n in range(1,11)}, 'Se esperan diez exposiciones de recuperación identificadas.')
recovery_decisions = {c[0] for c in rows('etapa-2/05_plan_recuperacion_90_dias.md')
                      if len(c)==3 and c[0] in set(stage2['decisiones_plan'])}
check(recovery_decisions==set(stage2['decisiones_plan']), 'Faltan decisiones del plan de 90 días.')

# Propuesta integrada: comprobar operaciones y coherencia, sin certificar factibilidad.
proposal = json.loads(src('etapa-2/parametros_propuesta.json').read_text())
limit2 = Decimal(str(proposal['finanzas']['limite_total_propuesto_mm']))
requested = {c[0]:number(c[2]) for c in rows('etapa-2/08_recomendacion_ejecutiva.md')
             if len(c)==3 and re.fullmatch(r'AUT-\d\d',c[0])}
expected_requested = dict(zip((f'AUT-{n:02d}' for n in range(1,7)),
                             (limit2,limit2-bac2,limit2-ac2,limit2-ac2-extra2,
                              expected_forecast['FC-03']-limit2,expected_forecast['FC-04']-limit2)))
check(set(requested)==set(expected_requested), 'Faltan reglas financieras AUT de la propuesta.')
for key,value in expected_requested.items():
    check(key in requested and abs(requested[key]-value)<=Decimal('0.005'),
          f'Regla financiera de recuperación incorrecta: {key}')
# Descomposición académica asumida: comprobar sumas sin certificar costos/cancelabilidad.
recovery_budget = proposal['presupuesto_recuperacion']
budget_items = recovery_budget['partidas_restante_original']
protected2 = sum(Decimal(str(x['mm'])) for x in budget_items if x['tratamiento']=='Proteger')
deferred2 = sum(Decimal(str(x['mm'])) for x in budget_items if x['tratamiento']=='Diferir')
contingency2 = Decimal(str(recovery_budget['contingencia_mm']))
check(contingency2>=0 and Decimal(str(proposal['finanzas']['contingencia_recuperacion_mm']))==contingency2,
      'La provisión supuesta de recuperación difiere entre parámetros.')
check(protected2+deferred2==bac2-ev2, 'La distribución supuesta debe conservar los 700 restantes originales.')
check(len(budget_items)==8 and {x['id'] for x in budget_items}=={f'PR-{n:02d}' for n in range(1,9)},
      'Se esperan ocho partidas supuestas de recuperación distintas.')
listed_items = {c[0]:(number(c[2]),c[3]) for c in rows('etapa-2/10_presupuesto_recuperacion_supuestos.md')
                if len(c)==4 and re.fullmatch(r'PR-\d\d',c[0])}
check(listed_items=={x['id']:(Decimal(str(x['mm'])),x['tratamiento']) for x in budget_items},
      'El presupuesto escrito y sus parámetros supuestos difieren.')
cost_before_contingency = ac2+protected2+extra2
recovery_envelope = cost_before_contingency+contingency2
stressed_recovery = ac2+protected2*(1+Decimal(str(recovery_budget['estres_costo_protegido_porcentaje']))/100)+extra2+contingency2
reactivated_scope2 = recovery_envelope+Decimal(str(recovery_budget['reactivacion_diferidos_mm_supuesto']))
persisted_cpi2 = ac2+protected2/(ev2/ac2)+extra2+contingency2
expected_pre = dict(zip((f'PRE-{n:02d}' for n in range(1,13)),
                       (ac2,protected2,extra2,cost_before_contingency,contingency2,recovery_envelope,
                        deferred2,recovery_envelope-bac2,recovery_envelope-ac2,stressed_recovery,
                        reactivated_scope2,persisted_cpi2)))
listed_pre = {c[0]:number(c[2]) for c in rows('etapa-2/10_presupuesto_recuperacion_supuestos.md')
              if len(c)==3 and re.fullmatch(r'PRE-\d\d',c[0])}
check(set(listed_pre)==set(expected_pre), 'Faltan componentes del puente financiero supuesto PRE.')
for key,value in expected_pre.items():
    check(key in listed_pre and abs(listed_pre[key]-value)<=Decimal('0.005'),
          f'El puente financiero supuesto difiere de sus componentes: {key}')
check(recovery_envelope<=limit2 and recovery_budget['ia_ahorro_contabilizado_mm']==0
      and recovery_budget['costo_futuro_diferido_no_es_ahorro_total'] is True
      and recovery_budget['reactivacion_automatica'] is False
      and Decimal(str(recovery_budget['reactivacion_diferidos_mm_supuesto']))==deferred2,
      'La propuesta debe caber en el límite, sin ahorro atribuido a IA ni costo diferido borrado.')
proposal_assumptions = {c[0] for c in rows('etapa-2/09_decisiones_y_supuestos.md')
                        if len(c)==4 and re.fullmatch(r'SR2-\d\d',c[0])}
check(proposal_assumptions=={f'SR2-{n:02d}' for n in range(1,26)}, 'Faltan supuestos propuestos de recuperación.')

# Cierre por recursos: comprobar cuentas, capacidad e integridad de la propuesta, no precios de mercado.
resource_model = json.loads(src('etapa-2/modelo_recursos_2026-12-02.json').read_text())
resource_roles = resource_model['roles']
resource_services = resource_model['servicios']
resource_results = resource_model['resultados']
resource_by_package = {f'PR-{n:02d}':Decimal(0) for n in range(1,6)}
check(len(resource_roles)==15 and len({x['id'] for x in resource_roles})==15,
      'El cierre debe conservar quince perfiles distintos.')
for role in resource_roles:
    weeks = role['jornadas_por_semana']
    check(len(weeks)==13 and sum(weeks)==role['jornadas_totales']
          and all(0<=d<=role['personas_max']*5 for d in weeks),
          f'Capacidad o jornadas incoherentes en {role["id"]}.')
    role_cost = Decimal(str(role['tarifa_jornada_mm']))*sum(weeks)
    check(role_cost==Decimal(str(role['costo_mm'])), f'Costo por perfil incorrecto: {role["id"]}')
    resource_by_package[role['partida']] += role_cost
    extra_days = resource_model['alternativa_carga_semanal'].get(role['id'],[0]*13)
    for week,(normal,extra) in enumerate(zip(weeks,extra_days),1):
        reinforcement = resource_model['alternativa_refuerzos'].get(role['id'],{})
        additional = reinforcement.get('personas_adicionales',0) if week in reinforcement.get('semanas',[]) else 0
        check(normal+extra<=(role['personas_max']+additional)*5,
              f'La alternativa sobrecarga {role["id"]} en S{week}.')
for service in resource_services:
    resource_by_package[service['partida']] += Decimal(str(service['mm']))
protected_estimate = sum(resource_by_package.values())
check(resource_by_package=={k:Decimal(str(v)) for k,v in resource_model['totales_partida'].items()},
      'Las partidas no suman perfiles y servicios del cierre.')
resource_written_roles = {c[0]:(number(c[4]),number(c[5]),number(c[6]))
                          for c in rows('etapa-2/12_cierre_recuperacion.md')
                          if len(c)==7 and re.fullmatch(r'R\d\d',c[0])}
check(resource_written_roles=={x['id']:(Decimal(x['jornadas_totales']),Decimal(str(x['tarifa_jornada_mm'])),Decimal(str(x['costo_mm']))) for x in resource_roles},
      'Los perfiles escritos del cierre difieren del modelo calculable.')
written_packages = {c[0]:number(c[1]) for c in rows('etapa-2/12_cierre_recuperacion.md')
                    if len(c)==4 and re.fullmatch(r'PR-\d\d',c[0])}
check(written_packages==resource_by_package and protected_estimate<=protected2,
      'La estimación por recursos no coincide con partidas o excede el techo protegido.')
for cells in rows('etapa-2/12_cierre_recuperacion.md'):
    if len(cells)==5 and re.fullmatch(r'S\d+',cells[0]):
        week_index=int(cells[0][1:])-1
        days=sum(x['jornadas_por_semana'][week_index] for x in resource_roles)
        check(number(cells[2])==days and abs(number(cells[3])-Decimal(days)/5)<=Decimal('0.005'),
              f'Carga semanal escrita incorrecta: {cells[0]}')
alternative_cost = sum(Decimal(str(x['mm'])) for x in resource_model['alternativa_partidas'])
for item in resource_model['alternativa_partidas']:
    if item['jornadas'] is not None:
        check(Decimal(item['jornadas'])*Decimal(str(item['tarifa_mm']))==Decimal(str(item['mm'])),
              f'Costo de alternativa incorrecto: {item["id"]}')
resource_expected = {
    'protegido_estimado_mm':protected_estimate,
    'costo_restante_sin_reserva_mm':protected_estimate+extra2,
    'eac_sin_reserva_mm':ac2+protected_estimate+extra2,
    'envolvente_prevision_mm':ac2+protected_estimate+extra2+contingency2,
    'margen_limite_sin_comprometer_mm':limit2-ac2-protected_estimate-extra2-contingency2,
    'alternativa_adicional_mm':alternative_cost,
    'alternativa_eac_sin_reserva_mm':ac2+protected_estimate+Decimal(20)+alternative_cost,
    'alternativa_envolvente_mm':ac2+protected_estimate+Decimal(20)+alternative_cost+contingency2,
    'estres_20_eac_mm':ac2+protected_estimate*Decimal('1.2')+extra2,
    'estres_20_margen_limite_mm':limit2-ac2-protected_estimate*Decimal('1.2')-extra2,
    'cpi_historico_persistente_eac_mm':ac2+protected_estimate/(ev2/ac2)+extra2,
    'reactivacion_150_mas_prevision_mm':ac2+protected_estimate+extra2+contingency2+deferred2,
}
for key,value in resource_expected.items():
    check(abs(Decimal(str(resource_results[key]))-value)<=Decimal('0.00001'),
          f'Resultado del cierre por recursos incorrecto: {key}')
check(resource_expected['envolvente_prevision_mm']<=limit2,
      'La previsión con provisión supera el máximo solicitado.')
tcpi_written = {c[0]:number(c[2]) for c in rows('etapa-2/04_finanzas_y_beneficios.md')
                if len(c)==4 and re.fullmatch(r'TCPI-\d\d',c[0])}
recovery_work = protected_estimate+extra2
for key,value in {'TCPI-01':(bac2-ev2)/(bac2-ac2),'TCPI-02':Decimal(1),'TCPI-03':recovery_work/(recovery_work+contingency2)}.items():
    check(key in tcpi_written and abs(tcpi_written[key]-value)<=Decimal('0.00005'),
          f'TCPI incorrecto o base desactualizada: {key}')
tranches2 = proposal['financiacion_tramos']
check(sum(Decimal(str(x['mm'])) for x in tranches2)==limit2-ac2
      and Decimal(str(tranches2[-1]['mm']))==contingency2
      and [x['dia'] for x in tranches2[:-1]]==[plan2_days for plan2_days in (proposal['plan']['diagnostico_autorizacion_dia'],
          proposal['plan']['revision_temprana_dia'],42)],
      'Los tramos de financiación deben sumar el restante autorizado y respetar los gates D7, D14 y D42.')
campaign2 = proposal['campana']
check(campaign2['base']=='acotada' and campaign2['cache_pago_prueba_mm']+campaign2['cache_pago_restante_mm']==extra2
      and campaign2['cache_prueba_dia']==proposal['plan']['revision_temprana_dia'],
      'La campaña base y el pago por fases de eventos/caché deben coincidir con el caso y el plan.')
plan2 = proposal['plan']
check(plan2['fin_cache_dia']==plan2['inicio_cache_dia']+plan2['duracion_cache_dias_calendario']-1,
      'Las fechas propuestas de eventos/caché no coinciden con su duración inclusiva.')
check(plan2['duracion_cache_dias_calendario']==stage2['eventos']['eventos_cache_semanas_trabajo']*7,
      'Revisar la conversión explícita de semanas de trabajo a días calendario.')
check(plan2['dias_calendario']==stage2['corte']['horizonte_recuperacion_dias']==plan2['revision_valor_dia'],
      'El plan debe conservar el horizonte de recuperación de 90 días.')
check(plan2['dia_campana_aproximado']==stage2['corte']['semanas_aproximadas_hasta_black_friday']*7,
      'El hito aproximado de campaña no coincide con las ocho semanas del escenario.')
ordered_days = [plan2[k] for k in ('diagnostico_autorizacion_dia','inicio_cache_dia',
                'revision_temprana_dia','limite_entrega_wms_propuesto_dia','fin_cache_dia',
                'prueba_integrada_desde_dia','go_no_go_dia','salida_gradual_desde_dia',
                'salida_gradual_hasta_dia','congelamiento_desde_dia','dia_campana_aproximado','revision_valor_dia')]
check(all(a<b for a,b in zip(ordered_days,ordered_days[1:])),
      'Secuencia de recuperación, aceptación, salida y campaña inconsistente.')
check(plan2['integracion_y_pruebas_iniciales_hasta_dia']==plan2['fin_cache_dia'],
      'El cierre inicial de integración debe coincidir con la ruta propuesta.')
observation2 = proposal['observacion_disponibilidad']
check(observation2['primera_exposicion_nueva_version_dia']==plan2['salida_gradual_desde_dia']
      and observation2['primera_ventana_completa_dia']==observation2['primera_exposicion_nueva_version_dia']+observation2['ventana_corta_dias'],
      'La ventana de disponibilidad propuesta debe respetar el inicio real de exposición.')
check(observation2['campana_dia_aproximado']==plan2['dia_campana_aproximado']
      and observation2['acredita_siete_dias_antes_de_campana'] is False
      and observation2['primera_ventana_completa_dia']>plan2['dia_campana_aproximado'],
      'No se puede acreditar una ventana completa de siete días antes de campaña con la ruta actual.')
inventory2 = proposal['aceptacion_inventario']
check(inventory2['retraso_max_propuesto_segundos']>0
      and inventory2['exactitud_fisica_objetivo_porcentaje']==98
      and inventory2['comparabilidad_con_95_original_confirmada'] is False
      and inventory2['salida_sin_integridad_de_reserva_permitida'] is False,
      'Mantener criterios propuestos de inventario e incertidumbre del método histórico.')
load2 = proposal['aceptacion_carga']
check(load2['multiplo_trafico_esperado']==stage2['eventos']['trafico_esperado_multiplo'],
      'La prueba de campaña debe contrastarse con la demanda esperada del caso.')
check(load2['duracion_minutos']>0 and load2['factor_max_p95_sobre_linea_base_1x']>0
      and 0<=load2['tasa_error_aplicacion_max_porcentaje']<100,
      'Parámetros de aceptación de carga inválidos.')
check(load2['criticos_seguridad_sin_mitigar_permitidos']==0
      and load2['pedidos_perdidos_o_duplicados_sin_conciliar_permitidos']==0,
      'La propuesta no permite críticos de seguridad o pedidos sin conciliar.')

# Preparación de exposición: orden, reparto, tiempos y extensión estimada del texto hablado.
deck2 = json.loads(src('presentacion/etapa-2/mapa.json').read_text())['laminas']
presentation2 = proposal['presentacion']
check(len(deck2)==presentation2['laminas_principales']==stage2['presentacion']['laminas_principales_sugeridas_hasta'],
      'El mapa de exposición debe conservar doce láminas principales.')
check([s['numero'] for s in deck2]==list(range(1,len(deck2)+1)), 'Numeración de láminas etapa 2 inconsistente.')
check([s['minutos'] for s in deck2]==presentation2['minutos_por_lamina']
      and sum(s['minutos'] for s in deck2)==presentation2['minutos_exposicion']<=25,
      'El mapa de exposición de etapa 2 debe sumar sus minutos sin pasar los 25 de la pauta.')
check(presentation2['minutos_defensa']==stage2['presentacion']['defensa_recomendada_min']
      and presentation2['minutos_exposicion']+presentation2['minutos_defensa']<=stage2['presentacion']['duracion_maxima_min'],
      'Exposición y defensa de etapa 2 exceden el formato de la pauta.')
check([s['expositor_propuesto'] for s in deck2]==presentation2['expositores_propuestos'],
      'El reparto propuesto de exposición difiere entre mapa y parámetros.')
for slide in deck2:
    check(all(slide[k] for k in ('titulo','funcion','texto_visible','forma_visual','fuente','respaldo')),
          f'Lámina sin contenido o respaldo: {slide["numero"]}')
mapped_rows = [c for c in rows('presentacion/etapa-2/pauta_construccion.md')
               if len(c)==6 and c[0].isdigit()]
check(len(mapped_rows)==len(deck2), 'La pauta escrita no contiene el mapa completo de etapa 2.')
for cells,slide in zip(mapped_rows,deck2):
    check(int(cells[0])==slide['numero'] and number(cells[1])==Decimal(str(slide['minutos']))
          and cells[2]==slide['expositor_propuesto'] and cells[3]==slide['titulo'],
          f'Mapa escrito y JSON difieren en lámina {slide["numero"]}.')
speech2 = (root/'presentacion/etapa-2/guion.md').read_text()
speech_parts = [(n,who,clock,'\n'.join(l[1:].strip() for l in body.splitlines() if l.startswith('>')))
                for n,who,clock,body in re.findall(r'^## Lámina (\d+)\. [^\n]+\n\n\*\*([^*·]+?) · (\d+:\d\d)\*\*\n\n(.*?)(?=^## |\Z)',speech2,re.M|re.S)]
speech_counts = [len(re.findall(r'\S+',part[3])) for part in speech_parts]
check([int(p[2].split(':')[0])*60+int(p[2].split(':')[1]) for p in speech_parts]==[round(s['minutos']*60) for s in deck2],
      'Los tiempos del guion de etapa 2 difieren del mapa.')
speech_control = json.loads(src('presentacion/etapa-2/control_guion.json').read_text())
check(len(speech_parts)==len(deck2) and [int(p[0]) for p in speech_parts]==[s['numero'] for s in deck2],
      'Faltan láminas o hay desorden en el guion de etapa 2.')
check([p[1] for p in speech_parts]==[s['expositor_propuesto'] for s in deck2],
      'El guion y el mapa asignan distintos expositores propuestos.')
check(speech_counts==speech_control['palabras_por_lamina']
      and sum(speech_counts)==speech_control['palabras_totales'],
      'Actualizar el control de extensión: cambió el texto hablado de etapa 2.')
rate2 = presentation2['palabras_minuto_referencia']
check(rate2>0 and rate2==speech_control['referencia_palabras_minuto'], 'Referencia de velocidad de guion inconsistente.')
if rate2>0:
    check(abs(sum(speech_counts)/rate2-speech_control['lectura_estimada_minutos'])<0.005,
          'La duración estimada de lectura no coincide con palabras/velocidad.')
    check(all(count/rate2<=slide['minutos'] for count,slide in zip(speech_counts,deck2)),
          'Una lámina excede su ventana incluso antes de pausas, según la referencia declarada.')
check(presentation2['minutos_exposicion']<=speech_control['minutos_pauta']==25
      and speech_control['incluye_pausas_en_conteo'] is False,
      'El control del guion debe distinguir lectura estimada de ensayo real.')

# Estimación y WSJF recibidos: operaciones verificables, sin certificar hipótesis.
epics = {}
listed_pert_total = None
categories = {}
listed_cost_total = None
funding = {}
capacity = {}
budget = {}
for cells in rows('trabajo/06_estimacion.md'):
    if len(cells) == 7 and re.fullmatch(r'E\d+(?:a|b)?', cells[0]):
        o,m,pess,listed_e,listed_sigma = map(number,cells[2:7])
        e = (o+4*m+pess)/6
        sigma = (pess-o)/6
        check(o <= m <= pess, f'Rango PERT inválido: {cells[0]}')
        check(abs(listed_e-e) <= Decimal('0.051'), f'Esperado PERT incorrecto: {cells[0]}')
        check(abs(listed_sigma-sigma) <= Decimal('0.051'), f'Sigma PERT incorrecta: {cells[0]}')
        epics[cells[0]] = (o,m,pess,e,sigma)
    elif len(cells) == 7 and cells[0] == 'Total':
        listed_pert_total = tuple(map(number,cells[2:7]))
    elif len(cells) == 6 and re.fullmatch(r'COST-\d\d',cells[0]):
        base,low,high = map(number,cells[2:5])
        check(low <= base <= high, f'Rango presupuestario inválido: {cells[0]}')
        categories[cells[0]] = (base,low,high)
    elif len(cells) == 6 and cells[0] == 'Subtotal':
        listed_cost_total = tuple(map(number,cells[2:5]))
    elif len(cells) == 4 and cells[0] in {'T1','T2','T3','RES'}:
        funding[cells[0]] = number(cells[3])
    elif len(cells) == 5 and cells[0] in {'F1','F2','F3'}:
        cap,load,usage = number(cells[2]),number(cells[3]),number(cells[4].strip('%'))
        check(abs(load/cap*100-usage) < Decimal('0.005'), f'Utilización incorrecta: {cells[0]}')
        capacity[cells[0]] = (cap,load)
    elif len(cells) == 3 and cells[0] in {'Base de categorías','Reserva de contingencia','Marco preliminar total','Extremo alto de categorías'}:
        budget[cells[0]] = number(cells[1])
check(len(epics) == 12, 'Se esperan doce filas de épica: E1 a E11 con E8 desdoblada.')
if epics and listed_pert_total is not None:
    totals = tuple(sum(row[i] for row in epics.values()) for i in range(4))
    sigma_total = sum(row[4]**2 for row in epics.values()).sqrt()
    check(all(abs(a-b) <= Decimal('0.051') for a,b in zip(totals+(sigma_total,),listed_pert_total)), 'Total PERT o sigma total incorrectos.')
else:
    check(False, 'Falta total PERT verificable.')
check(len(categories) == 7, 'Se esperan siete categorías de costo.')
if categories:
    cost_totals = tuple(sum(row[i] for row in categories.values()) for i in range(3))
    check(cost_totals == listed_cost_total, 'Subtotal base/O/P incorrecto.')
    if len(budget) == 4:
        check(cost_totals[0] == budget['Base de categorías'], 'Base distinta de suma de categorías.')
        check(cost_totals[2] == budget['Extremo alto de categorías'], 'Extremo alto incorrecto.')
        check(budget['Base de categorías']+budget['Reserva de contingencia'] == budget['Marco preliminar total'], 'Base más reserva incorrecta.')
        check(budget['Marco preliminar total'] <= 1500, 'Marco preliminar supera techo del caso; revisar antes de comprometer.')
    else:
        check(False,'Faltan relaciones presupuestarias.')
check(len(funding) == 4 and len(capacity) == 3,'Faltan tramos de financiación o capacidad.')
if len(funding) == 4 and len(budget) == 4:
    check(sum(funding[k] for k in ['T1','T2','T3']) == budget['Base de categorías'],'Tramos no suman base.')
    check(funding['RES'] == budget['Reserva de contingencia'],'Reserva de tramos distinta de presupuesto.')
if len(capacity) == 3 and epics:
    check(all(c[0] > 0 for c in capacity.values()), 'Capacidad por tramo debe ser positiva.')
    check(abs(sum(c[1] for c in capacity.values())-sum(e[3] for e in epics.values())) < Decimal('0.01'),'Cargas por tramo no suman esfuerzo.')

ratios = {}
for cells in rows('trabajo/05_priorizacion.md'):
    if len(cells) == 8 and re.fullmatch(r'E\d+(?:a|b)?',cells[0]):
        v,u,risk,cod,size,listed = map(number,cells[2:8])
        check(v+u+risk == cod, f'Costo de retraso relativo incorrecto: {cells[0]}')
        check(size > 0 and abs(cod/size-listed) <= Decimal('0.051'),f'WSJF incorrecto: {cells[0]}')
        check(cells[0] in epics,f'WSJF sin esfuerzo definido: {cells[0]}')
        ratios[cells[0]] = listed
check(len(ratios) == 9,'Se esperan nueve ratios WSJF, además de tres épicas obligatorias.')

backlog = (root/'trabajo/04_alcance_y_backlog.md').read_text()
assumptions = (root/'registros/acuerdos_y_supuestos.md').read_text()
for path in (root/'trabajo').glob('[0-9][0-9]_*.md'):
    for ident in set(re.findall(r'\bSUP-\d\d\b', path.read_text())):
        check(ident in assumptions, f'Supuesto sin definición: {ident} en {path.name}')
    for ident in set(re.findall(r'\b(?:CAP|PAQ)-\d\d\b', path.read_text())):
        check(ident in backlog, f'Capacidad/paquete sin definición: {ident} en {path.name}')
# Comprobar las cantidades del roadmap; no acredita capacidad de despliegue.
accumulated = 0
waves = []
for cells in rows('trabajo/07_roadmap.md'):
    if len(cells) == 5 and (cells[0] == 'Piloto' or re.fullmatch(r'O[1-4]', cells[0])):
        valid = cells[2].isdigit() and cells[3].isdigit()
        check(valid, f'Cantidades de ola inválidas: {cells[0]}')
        if valid:
            accumulated += int(cells[2])
            check(accumulated == int(cells[3]), f'Acumulado incorrecto: {cells[0]}')
            waves.append(int(cells[2]))
check(len(waves) == 5 and accumulated == 68 and sum(waves[1:]) == 58, 'Revisar cobertura piloto/olas y objetivo 68.')

# Plan desarrollado: conserva PERT y cargas sin certificar productividad ni fechas.
allocation = {}
listed_allocation = None
prepilot = {}
listed_prepilot = None
cells_model = {}
for cells in rows('registros/plan_alcance_roadmap.md'):
    if len(cells) == 6 and cells[0] in epics:
        values = tuple(map(number, cells[1:]))
        check(all(v >= 0 for v in values), f'Carga negativa: {cells[0]}')
        check(abs(sum(values[:4])-values[4]) < Decimal('0.0003'), f'Suma por etapa incorrecta: {cells[0]}')
        check(abs(values[4]-epics[cells[0]][3]) < Decimal('0.0001'), f'La distribución altera PERT: {cells[0]}')
        allocation[cells[0]] = values
    elif len(cells) == 6 and cells[0] == 'Total':
        listed_allocation = tuple(map(number, cells[1:]))
    elif len(cells) == 3 and cells[0] in epics:
        prepilot[cells[0]] = tuple(map(number, cells[1:]))
    elif len(cells) == 3 and cells[0] == 'Total':
        listed_prepilot = tuple(map(number, cells[1:]))
    elif len(cells) == 3 and re.fullmatch(r'CEL-\d\d', cells[0]):
        cells_model[cells[0]] = number(cells[1])
check(set(allocation) == set(epics), 'La matriz de etapas debe cubrir todas las épicas, una vez.')
if allocation and listed_allocation:
    computed = tuple(sum(v[i] for v in allocation.values()) for i in range(5))
    check(all(abs(a-b) < Decimal('0.0003') for a,b in zip(computed,listed_allocation)), 'Totales de asignación por etapa incorrectos.')
    check(listed_allocation == (Decimal('47.7'),Decimal('23'),Decimal('5'),Decimal('28.3'),Decimal('104')), 'Cargas propuestas distintas de las conciliadas con el equipo.')
    if len(capacity) == 3:
        check(listed_allocation[0] == capacity['F1'][1] and listed_allocation[1] == capacity['F2'][1], 'F1/F2 no coinciden con estimación.')
        check(sum(listed_allocation[2:4]) == capacity['F3'][1], 'Campaña/R3 no suman F3.')

else:
    check(False, 'Falta total de matriz por etapa.')
check(set(prepilot) == {k for k,v in allocation.items() if v[0] > 0}, 'Corte piloto debe incluir todas las épicas con carga F1.')
if prepilot and listed_prepilot:
    check(tuple(sum(v[i] for v in prepilot.values()) for i in range(2)) == listed_prepilot, 'Total del corte piloto incorrecto.')
    check(listed_prepilot == (Decimal('36'),Decimal('11.7')), 'Corte piloto distinto de 36/11,7.')
    for ident,values in prepilot.items():
        check(all(v >= 0 for v in values) and abs(sum(values)-allocation[ident][0]) < Decimal('0.0001'), f'Corte piloto no conserva carga F1: {ident}')
else:
    check(False, 'Falta corte piloto verificable.')
check(len(cells_model) == 9, 'Faltan parámetros del mecanismo de altas propuesto.')
if len(cells_model) == 9:
    c = lambda i: cells_model[f'CEL-{i:02d}']
    check(c(1) == sum(waves[1:]), 'Modelo de altas distinto de 58 tiendas.')
    needed = c(1)*c(3)*c(6)
    effective = c(2)*c(3)*c(4)*c(5)
    gross = c(2)*c(3)*c(4)
    epic_gross = c(7)*c(8)*c(9)
    check(0 < c(5) <= 1 and needed <= effective, 'Altas no caben bajo disponibilidad propuesta.')
    check(gross <= epic_gross and c(7) == allocation['E11'][1], 'Células no caben en E11/R2 o se cambia su asignación.')


# Base vigente: los resultados se calculan desde parámetros y calendario Markdown.
base_params = {}
calendar = {}
stress_rows = {}
field_cost_rows = {}
for cells in rows('registros/base_ejecucion.md'):
    if len(cells) == 3 and re.fullmatch(r'BASE-\d\d', cells[0]):
        base_params[cells[0]] = number(cells[1])
    elif len(cells) == 4 and re.fullmatch(r'S\d\d', cells[0]):
        calendar[int(cells[0][1:])] = tuple(map(number, cells[1:]))
    elif len(cells) == 5 and re.fullmatch(r'EST-\d\d', cells[0]):
        stress_rows[cells[0]] = tuple(map(number, cells[2:]))
    elif len(cells) == 3 and cells[0] in {
        'Veinte persona-días de preparación adicional', 'Bolsa de traslados de cuatro células',
        'Resto para formación, adopción y operación/transición', 'Total COST-06'}:
        field_cost_rows[cells[0]] = number(cells[1])
check(set(base_params) == {f'BASE-{i:02d}' for i in range(1,27)}, 'Faltan parámetros de base de ejecución.')
check(set(calendar) == set(range(1,27)), 'El calendario debe contener S01 a S26 una vez.')
check(len(stress_rows) == 6, 'Faltan pasos del escenario de estrés.')
base_results = {}
if len(base_params) == 26 and len(calendar) == 26 and len(capacity) == 3 and len(cells_model) == 9:
    bp = lambda i: base_params[f'BASE-{i:02d}']
    for sprint, (paid, reserved, effective_units) in calendar.items():
        check(0 <= reserved <= paid and paid-reserved == effective_units,
              f'Calendario inconsistente en S{sprint:02d}.')
    paid_units = sum(v[0] for v in calendar.values())
    effective_units = sum(v[2] for v in calendar.values())
    rate = bp(5)*bp(3)/bp(4)
    teams_cost = paid_units*rate
    check(abs(teams_cost-categories['COST-01'][0]) < Decimal('0.00001'),
          'Calendario pagado no concilia COST-01; revisar tarifa o presupuesto.')
    f1_end, f2_end, gate2_sprint = map(int, [bp(7),bp(8),bp(9)])
    calculated_capacity = {
        'F1':sum(v[2] for s,v in calendar.items() if 1 < s <= f1_end),
        'F2':sum(v[2] for s,v in calendar.items() if f1_end < s <= f2_end),
        'F3':sum(v[2] for s,v in calendar.items() if s > f2_end),
    }
    check(all(calculated_capacity[k] == capacity[k][0] for k in calculated_capacity),
          'Capacidad de 06 distinta del calendario vigente.')
    check(effective_units == sum(v[0] for v in capacity.values()), 'Total efectivo distinto del calendario.')
    early_capacity = sum(v[2] for s,v in calendar.items() if s <= int(bp(6)))
    early_load = listed_prepilot[0]
    check(early_load <= early_capacity, 'El corte piloto excede capacidad efectiva con arranque.')
    campaign_capacity = sum(v[2] for s,v in calendar.items() if f2_end < s < gate2_sprint)
    campaign_capacity += calendar[gate2_sprint][2]*bp(10)
    later_capacity = calculated_capacity['F3']-campaign_capacity
    check(listed_allocation[2] <= campaign_capacity and listed_allocation[3] <= later_capacity,
          'Carga campaña/R3 excede capacidad calculada por calendario.')
    # La celda comparada informa habilitación y otra aporta acompañamiento.
    expected_cell_params = {1:bp(14),2:bp(11),3:bp(12),4:bp(17),5:bp(13),
                            6:bp(15)/bp(12),7:allocation['E11'][1],8:bp(1),9:bp(2)}
    check(all(cells_model[f'CEL-{i:02d}'] == value for i,value in expected_cell_params.items()),
          'Parámetros CEL distintos de la base vigente.')
    required_habilitation = bp(14)*bp(15)
    required_hypercare = bp(14)*bp(16)
    required_field = required_habilitation+required_hypercare
    daily_capacity = bp(11)*bp(12)*bp(13)
    available_field = daily_capacity*bp(17)
    active_days = (required_field/daily_capacity).to_integral_value(rounding=ROUND_CEILING)
    total_days = active_days+bp(20)
    gross_cells = bp(11)*bp(12)*bp(17)
    internal_gross = allocation['E11'][1]*bp(1)*bp(2)
    check(required_field <= available_field and active_days <= bp(17) and total_days <= bp(21),
          'Habilitación/acompañamiento no caben en la base de células.')
    check(gross_cells+bp(18) == internal_gross+bp(19),
          'Preparación/células no concilian E11 y campo externo; no consumir holgura R2 por inferencia.')
    extra_field_cost = bp(19)*rate/(bp(1)*bp(2))
    remaining_change_cost = categories['COST-06'][0]-extra_field_cost-bp(22)
    expected_field_costs = {
        'Veinte persona-días de preparación adicional':extra_field_cost,
        'Bolsa de traslados de cuatro células':bp(22),
        'Resto para formación, adopción y operación/transición':remaining_change_cost,
        'Total COST-06':categories['COST-06'][0],
    }
    check(set(field_cost_rows) == set(expected_field_costs), 'Falta descomposición de COST-06.')
    check(all(abs(field_cost_rows.get(k,Decimal('-1'))-v) <= Decimal('0.0001')
              for k,v in expected_field_costs.items()), 'COST-06 no concilia campo, viajes y resto.')
    check(remaining_change_cost >= 0, 'Campo/viajes exceden COST-06.')
    # Leer el estrés y los topes; no convertir sus condiciones en ofertas reales.
    check(abs(categories['COST-01'][2]-teams_cost*(1+bp(23))) < Decimal('0.0001'),
          'Estrés COST-01 no concilia tarifa y calendario.')
    periods_after_gate2 = bp(4)-bp(9)+(1-bp(10))
    canceled_cost = periods_after_gate2*rate*(1+bp(23))
    reduced_later_capacity = later_capacity-periods_after_gate2
    reduced_later_load = listed_allocation[3]-epics['E10'][3]-epics['E8b'][3]
    check(reduced_later_load <= reduced_later_capacity, 'R3 reducido no cabe tras retirar el equipo.')
    reductions = [Decimal(0),Decimal(0),canceled_cost,
                  categories['COST-02'][2]-bp(24),categories['COST-03'][2]-bp(25),
                  categories['COST-04'][2]-bp(26)]
    check(all(value >= 0 for value in reductions), 'Tope superior al extremo de referencia.')
    stress_total = sum(v[2] for v in categories.values())
    raw_stress = stress_total
    ceiling = budget['Marco preliminar total']
    for i,reduction in enumerate(reductions,1):
        stress_total -= reduction
        expected_row = (reduction,stress_total,max(Decimal(0),stress_total-ceiling))
        actual = stress_rows.get(f'EST-{i:02d}')
        check(actual is not None and all(abs(a-b) <= Decimal('0.0001') for a,b in zip(actual,expected_row)),
              f'Escalera de estrés EST-{i:02d} no corresponde a calendario/categorías/topes.')
    check(stress_total <= ceiling, 'Las palancas propuestas todavía exceden el techo; falta decisión.')
    base_results = dict(paid=paid_units,effective=effective_units,pilot_load=early_load,
                        pilot_capacity=early_capacity,pilot_usage=early_load/early_capacity*100,
                        field_required=required_field,field_available=available_field,
                        days=total_days,window=bp(21),raw_stress=raw_stress,
                        mitigated_stress=stress_total,ceiling=ceiling)

members = [cells[0] for cells in rows('EQUIPO.md') if cells[0] not in {'Integrante', '---'}]
check(len(members) == 4 and len(set(members)) == 4, 'La nómina activa debe contener cuatro integrantes distintos.')

# El archivo recibido es fuente, no la versión común editable.
source_digest = re.search(r'SHA-256 del avance preservado: `([0-9a-f]{64})`', (root/'insumos/README.md').read_text())
check(source_digest is not None, 'Falta hash del avance recibido.')
if source_digest:
    check(hashlib.sha256((root/'insumos/avance_equipo_2026-10-21.md').read_bytes()).hexdigest() == source_digest.group(1), 'El avance preservado cambió; editar la integración en trabajo/.')

# El nuevo insumo se conserva como fuente, no como documento corregido.
new_digest = re.search(r'SHA-256 del avance del 23: `([0-9a-f]{64})`', (root/'insumos/README.md').read_text())
check(new_digest is not None, 'Falta hash del avance recibido el 23.')
if new_digest:
    check(hashlib.sha256((root/'insumos/avance_equipo_2026-10-23.md').read_bytes()).hexdigest() == new_digest.group(1),'El avance recibido del 23 fue modificado.')

# Antecedente del 22: comprobar operaciones archivadas, no su vigencia o dotación.
parameters = {}
listed_calculations = {}
for cells in rows('registros/escenario_provisional.md'):
    if re.fullmatch(r'PAR-\d\d', cells[0]):
        parameters[cells[0]] = number(cells[1])
    elif re.fullmatch(r'CAL-\d\d', cells[0]):
        listed_calculations[cells[0]] = number(cells[1])
check(len(parameters) == 15, 'Revisar los quince parámetros del modelo de habilitación.')
if len(parameters) == 15:
    q = lambda n: parameters[f'PAR-{n:02d}']
    extra = q(2)-q(1)
    required = extra*q(3)*q(4)
    effective = q(5)*q(3)*q(6)*q(7)
    expected_calculations = {
        'CAL-01': extra, 'CAL-02': required, 'CAL-03': effective,
        'CAL-04': effective // (q(3)*q(4)),
        'CAL-05': q(5)*q(3)*q(8)*q(7),
        'CAL-06': q(1)*q(3)*q(4), 'CAL-07': q(2)*q(9)*q(10),
        'CAL-08': q(13)*q(14)*q(15),
        'CAL-09': q(5)*q(3)*(q(6)+q(8)), 'CAL-10': effective-required,
    }
    check(listed_calculations == expected_calculations, 'Cantidades calculadas no corresponden a parámetros de habilitación.')
    check(q(11)*q(3)*q(12) >= expected_calculations['CAL-06'], 'Capacidad de piloto insuficiente bajo parámetros.')
    check(0 < q(7) <= 1, 'Disponibilidad efectiva debe estar entre 0 y 1.')
    check(effective >= required, 'La expansión no cabe en ventana planificada bajo los parámetros actuales.')

slides = []
for cells in rows('presentacion/pauta_construccion.md'):
    if len(cells) == 7 and cells[0].isdigit():
        slides.append((int(cells[0]), number(cells[1])))
check([n for n, minutes in slides] == list(range(1,13)), 'La pauta de construcción propone doce láminas numeradas en orden.')
check(sum(minutes for n, minutes in slides) == 25, 'La pauta de construcción debe sumar los 25 minutos propuestos.')

# Cobertura documental de interesados; no acredita satisfacción o aceptación.
stakeholders = {}
for cells in rows('registros/matriz_stakeholders.md'):
    if len(cells) == 7 and re.fullmatch(r'STK-\d\d', cells[0]):
        check(cells[0] not in stakeholders, f'Stakeholder duplicado: {cells[0]}')
        check(all(cells[i] for i in range(1,7)), f'Campos de interés/tensión/respuesta vacíos: {cells[0]}')
        stakeholders[cells[0]] = cells[1].split(', p. ')[0]
expected_stakeholders = [
    'Gerente General / Sponsor', 'Gerente Comercial', 'Gerente de Operaciones',
    'Gerente de Logística', 'Gerente de Tecnología', 'CISO', 'Gerente de Finanzas',
    'Gerentes de Tienda', 'Product Owner E-commerce', 'Arquitectura Empresarial',
    'Equipos de desarrollo', 'Proveedor WMS', 'Proveedor Cloud',
]
check(stakeholders == {f'STK-{i:02d}': name for i,name in enumerate(expected_stakeholders,1)},
      'La matriz debe conservar los trece stakeholders oficiales de pp. 6/7.')

for error in errors:
    print('ERROR:', error)
if errors:
    sys.exit(1)
print(f'OK: {len(paths)} archivos, siete entregables, pesos de rúbrica 100%, {transcripts} transcripciones y {segments} segmentos.')
print(f'OK: fuentes, {presentations} presentaciones, enlaces y nómina de cuatro; sin rutas personales o contactos detectados por las reglas textuales. Capturas docentes PPTX registradas aparte.')
print('OK: cálculos EVM y escenarios condicionados de etapa 2 desde entradas de la clase 7; no certifica forecast.')
print('OK: PDF oficial y capturas registrados por huella; seis indicadores de calidad, cinco de negocio y operadores, rúbrica etapa 2, diez riesgos y seis decisiones de recuperación.')
print('OK: reglas financieras AUT, ruta propuesta de 90 días, doce láminas/25 minutos y extensión del guion de etapa 2. No certifica factibilidad ni ensayo.')
print('OK: WSJF, PERT, categorías presupuestarias, tramos y cargas de etapa 1; pauta de 12 láminas/25 minutos.')
print('OK: calendario, campo externo, acompañamiento y escalera de estrés calculados desde base_ejecucion.md.')
print('OK: trece stakeholders con interés, tensión, respuesta y evidencia previstos; no certifica satisfacción ni nota.')
if base_results:
    b = base_results
    print(f"BASE ETAPA 1: {b['paid']:g} pagados/{b['effective']:g} efectivos; corte {b['pilot_load']:g}/{b['pilot_capacity']:g} ({b['pilot_usage']:.2f}%); campo {b['field_required']:g}/{b['field_available']:g}; actividad/preparación {b['days']:g}/{b['window']:g} días.")
    print(f"ESTRÉS ETAPA 1 MM: bruto {b['raw_stress']:g}; con reducción/topes condicionados {b['mitigated_stress']:.4f}; techo {b['ceiling']:g}.")
print(f"ETAPA 2 MM: BAC {sf['BAC']}; PV {sf['PV']}; EV {sf['EV']}; AC {sf['AC']}; eventos/caché propuesto {sf['costo_propuesto_eventos_cache']}. No trasladar reserva de etapa 1.")
print(f'TECHOS DE CONTROL MM: protegido {protected2}; retirado {deferred2}; envolvente máxima {recovery_envelope}. No son la nueva previsión por recursos.')
print(f'CIERRE POR RECURSOS MM: protegido {protected_estimate}; EAC {resource_expected["eac_sin_reserva_mm"]}; con provisión {resource_expected["envolvente_prevision_mm"]}; margen sin compromiso {resource_expected["margen_limite_sin_comprometer_mm"]}; alternativa con provisión {resource_expected["alternativa_envolvente_mm"]}. Tarifas y disponibilidad hipotéticas.')
print('OK: costos por perfiles/jornadas/servicios, capacidad semanal normal y alternativa, y bases TCPI verificadas internamente; sin validación empresarial ni ensayo.')
print('REVISAR ETAPA 1: ratificación de base, recursos de campo, traslados, precios máximos/cancelabilidad y datos de beneficio. Antecedente histórico, sin aprobación certificada.')
print('REVISAR ETAPA 2: ratificar supuestos del cierre y reparto; trasladar cambios a la presentación remota y revisar exportación; ensayar y confirmar hora/formato de carga. Pruebas y contrataciones del escenario no se presentan como realizadas.')
