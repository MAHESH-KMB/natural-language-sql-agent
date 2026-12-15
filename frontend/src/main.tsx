import {useState} from "react";
import {createRoot} from "react-dom/client";
import "./style.css";
type Result={sql:string;rows:Record<string,unknown>[];summary:string;attempts:number};
function App(){
 const [question,setQuestion]=useState(""),[result,setResult]=useState<Result|null>(null),[error,setError]=useState(""),[busy,setBusy]=useState(false),[metric,setMetric]=useState("");
 const columns=Object.keys(result?.rows[0]??{});
 const numeric=columns.filter(c=>result?.rows.every(r=>r[c]!==null&&r[c]!==""&&["number","string"].includes(typeof r[c])&&Number.isFinite(Number(r[c]))));
 const selected=numeric.includes(metric)?metric:numeric[0];
 const chartRows=result?.rows.slice(0,20)??[];
 const max=Math.max(1,...chartRows.map(r=>Math.abs(Number(r[selected]))||0));
 async function ask(){setBusy(true);setError("");setResult(null);try{const res=await fetch("/api/ask",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({question})});const data=await res.json();if(!res.ok)throw new Error(typeof data.detail==="string"?data.detail:"Request failed");setResult(data);setMetric("")}catch(e){setError(e instanceof Error?e.message:"Request failed")}finally{setBusy(false)}}
 return <main><header><small>AI / DATABASE ANALYTICS</small><h1>Natural language SQL agent</h1><p>Ask business questions and inspect the generated query and results.</p></header><section><form onSubmit={e=>{e.preventDefault();void ask()}}><label>Business question<textarea required maxLength={4000} value={question} onChange={e=>setQuestion(e.target.value)} placeholder="Which region has the highest revenue?"/></label><button disabled={busy}>{busy?"Analyzing…":"Run analysis"}</button></form>{error&&<p role="alert">{error}</p>}</section>{result&&<><section><h2>Business insights</h2><p>{result.summary}</p><small>{result.rows.length} returned rows · {result.attempts} generation attempts</small><h3>Generated SQL</h3><pre>{result.sql}</pre></section><section><h2>Query results</h2><div className="scroll"><table><thead><tr>{columns.map(c=><th key={c}>{c}</th>)}</tr></thead><tbody>{result.rows.map((r,i)=><tr key={i}>{columns.map(c=><td key={c}>{String(r[c]??"—")}</td>)}</tr>)}</tbody></table></div>{!result.rows.length&&<p>No rows returned.</p>}</section>{selected&&<section><h2>Metric chart</h2><label>Numeric column <select value={selected} onChange={e=>setMetric(e.target.value)}>{numeric.map(c=><option key={c}>{c}</option>)}</select></label><small>First 20 rows · bar length represents absolute magnitude</small>{chartRows.map((r,i)=><div className="barrow" key={i}><span>{String(r[columns.find(c=>!numeric.includes(c))??""]??i+1)}</span><div className="track"><div className="bar" style={{width:(Math.abs(Number(r[selected]))/max*100)+"%"}}/></div><strong>{String(r[selected])}</strong></div>)}</section>}</>}<footer>Demo analytics · Read-only sales dataset</footer></main>
}
createRoot(document.getElementById("root")!).render(<App/>);
