from copy import deepcopy
import json
from django.test import SimpleTestCase
from .hidrogenio import executar_ciclo
from .services import MICRORREDES_PATH

class HidrogenioTests(SimpleTestCase):
    def test_demo_conserva_massa_e_limita_amostras(self):
        resultado = executar_ciclo()['resultado']
        resumo = resultado['resumo']
        self.assertEqual(resumo['amostras'], 201)
        self.assertAlmostEqual(resumo['massa_h2_inicial_kg'] + resumo['massa_h2_produzida_kg'] - resumo['massa_h2_consumida_kg'], resumo['massa_h2_final_kg'], places=9)
        self.assertGreater(resumo['energia_gerador_kwh'], 0)
        entrada = json.loads((MICRORREDES_PATH / 'Entradas/ciclo_pemfc_opem_padulles_demo.json').read_text(encoding='utf-8'))
        entrada['estudos']['transitorio_ciclo_hidrogenio']['duracao_s'] = 2000
        original = deepcopy(entrada)
        with self.assertRaisesRegex(ValueError, '10.000'):
            executar_ciclo(entrada)
        self.assertEqual(entrada, original)

    def test_api_rejeita_entrada_invalida(self):
        resposta = self.client.post('/api/microrredes/hidrogenio/', data=json.dumps({'entrada': []}), content_type='application/json')
        self.assertEqual(resposta.status_code, 400)
