"""Integração do estudo independente de H2 recebido em dezembro/2026."""
import json
import math
from pathlib import Path
import tempfile
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .services import MICRORREDES_PATH, _carregar_motor_fluxo_potencia, _FLUXO_POTENCIA_LOCK


def executar_ciclo(documento=None):
    if documento is None:
        documento = json.loads((MICRORREDES_PATH / 'Entradas/ciclo_pemfc_opem_padulles_demo.json').read_text(encoding='utf-8'))
    if not isinstance(documento, dict):
        raise ValueError('A entrada deve ser um objeto JSON.')
    with _FLUXO_POTENCIA_LOCK:
        _carregar_motor_fluxo_potencia()
        from microrredes.analises.transitorio_ciclo_hidrogenio import ConfiguracaoTransitorioCicloHidrogenio, TransitorioCicloHidrogenio
        with tempfile.TemporaryDirectory(prefix='cehtes-h2-') as pasta:
            entrada = Path(pasta) / 'entrada.json'
            entrada.write_text(json.dumps(documento, allow_nan=False), encoding='utf-8')
            cfg = ConfiguracaoTransitorioCicloHidrogenio.from_json(entrada)
            if not math.isfinite(cfg.duracao_s / cfg.passo_s) or cfg.duracao_s / cfg.passo_s > 10000:
                raise ValueError('Limite de 10.000 passos por estudo na interface.')
            resultado = TransitorioCicloHidrogenio(cfg).executar()
    return {'status': 'ok', 'origem': 'demonstracao' if documento.get('_nota') else 'arquivo_importado', 'nota': documento.get('_nota', 'Estudo independente: confira os parametros do arquivo importado.'), 'resultado': resultado}


@api_view(['POST'])
def ciclo_hidrogenio_view(request):
    try:
        return Response(executar_ciclo(request.data.get('entrada')))
    except (ValueError, TypeError, KeyError, OverflowError) as exc:
        return Response({'erro': str(exc)}, status=400)
