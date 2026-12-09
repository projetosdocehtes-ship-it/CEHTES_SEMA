import { useState } from 'react'
import api from '../api'
import { TimeChart } from './TransientResults'

export default function HydrogenStudy() {
  const [input, setInput] = useState(null)
  const [filename, setFilename] = useState('Demonstração Padullès-I')
  const [result, setResult] = useState(null)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState('')
  async function load(event) {
    const file = event.target.files[0]
    if (!file) return
    setResult(null); setError(''); setInput(null); setFilename('Demonstração Padullès-I')
    try {
      if (file.size > 1000000) throw new Error('Use um JSON de até 1 MB.')
      const data = JSON.parse(await file.text())
      if (!data || Array.isArray(data) || typeof data !== 'object') throw new Error('A entrada deve ser um objeto JSON.')
      setInput(data); setFilename(file.name)
    } catch (e) { setError(e.message) }
  }
  async function run() {
    setBusy(true); setError(''); setResult(null)
    try { const response = await api.post('microrredes/hidrogenio/', { entrada: input }); setResult(response.data) }
    catch (e) { setError(e.response?.data?.erro || e.message) }
    finally { setBusy(false) }
  }
  const rows = result?.resultado?.serie_temporal || []
  const series = Object.fromEntries(['tempo_s', 'massa_h2_tanque_kg', 'potencia_gerador_W', 'potencia_eletrolisador_stack_W', 'potencia_liquida_W'].map(key => [key, rows.map(row => row[key])]))
  const event = { inicio_s: 0, fim_s: 0, ocultarLegenda: true }
  return <section className="workspace-card" style={{ padding: 24 }} aria-label="Ciclo de hidrogênio">
    <h3>Microrredes — ciclo de hidrogênio</h3>
    <p>Atualização de dezembro/2026: eletrólisador PEM, tanque, célula a combustível e motor a hidrogênio. Estudo independente do diagrama do projeto selecionado.</p>
    <p>A demonstração Padullès-I usa parâmetros ilustrativos e eletrólisador sem corrente. Importe um arquivo com dados medidos para estudar seu equipamento.</p>
    <label>Importar parâmetros do ciclo (JSON) <input type="file" accept=".json,application/json" onChange={load} disabled={busy} /></label>
    <p>Entrada: {filename}</p>
    <div className="result-json-buttons"><button className="power-flow-btn" onClick={run} disabled={busy}>{busy ? 'Calculando ciclo...' : 'Executar ciclo de hidrogênio'}</button><button className="secondary-btn" disabled={busy} onClick={() => { setInput(null); setFilename('Demonstração Padullès-I'); setResult(null); setError('') }}>Usar demonstração</button></div>
    {error && <p role="alert">{error}</p>}
    {result && <><p>{result.nota}</p><p>Estoque inicial: {result.resultado.resumo.massa_h2_inicial_kg} kg · Estoque final: {result.resultado.resumo.massa_h2_final_kg} kg · Energia gerada: {result.resultado.resumo.energia_gerador_kwh} kWh</p>
      <TimeChart title="Potências do ciclo" unit="W" series={series} event={event} keys={[["potencia_gerador_W", "Gerador"], ["potencia_eletrolisador_stack_W", "Eletrólisador"], ["potencia_liquida_W", "Líquida"]]} />
      <TimeChart title="Estoque de hidrogênio" unit="kg" series={series} event={event} keys={[["massa_h2_tanque_kg", "H₂ no tanque"]]} />
    </>}
  </section>
}
