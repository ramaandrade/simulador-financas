import { useMemo, useState } from 'react';
import {
  ArrowDownRight,
  ArrowRight,
  ArrowUpRight,
  Check,
  CircleHelp,
  Coins,
  CreditCard,
  Landmark,
  Leaf,
  PiggyBank,
  ShieldCheck,
  Sparkles,
  Wallet,
} from 'lucide-react';
import './FinancasPessoais.css';

const moeda = new Intl.NumberFormat('pt-BR', {
  style: 'currency',
  currency: 'BRL',
  maximumFractionDigits: 2,
});

const secoes = [
  { id: 'planejamento', label: 'Planejamento', icon: <Wallet size={18} />, numero: '01' },
  { id: 'investimentos', label: 'Investimentos', icon: <Landmark size={18} />, numero: '02' },
  { id: 'dividas', label: 'Endividamentos', icon: <CreditCard size={18} />, numero: '03' },
];

function Campo({ label, prefixo, value, onChange, min = 0, step = '0.01', sufixo }) {
  return (
    <label className="finance-field">
      <span>{label}</span>
      <span className="finance-input-wrap">
        {prefixo && <span className="finance-input-affix">{prefixo}</span>}
        <input
          type="number"
          min={min}
          step={step}
          value={value}
          onChange={(event) => onChange(Number(event.target.value))}
        />
        {sufixo && <span className="finance-input-affix">{sufixo}</span>}
      </span>
    </label>
  );
}

function AppCard({ icon, eyebrow, title, description, children }) {
  return (
    <article className="finance-card">
      <div className="finance-card-heading">
        <span className="finance-card-icon">{icon}</span>
        <span className="finance-eyebrow">{eyebrow}</span>
      </div>
      <h2>{title}</h2>
      <p className="finance-card-description">{description}</p>
      {children}
    </article>
  );
}

export default function FinancasPessoais() {
  const [aba, setAba] = useState('planejamento');
  const [renda, setRenda] = useState(5200);
  const [fixas, setFixas] = useState(2450);
  const [variaveis, setVariaveis] = useState(1350);
  const [capital, setCapital] = useState(1000);
  const [aporte, setAporte] = useState(300);
  const [taxaAnual, setTaxaAnual] = useState(8);
  const [prazo, setPrazo] = useState(36);
  const [saldoDevedor, setSaldoDevedor] = useState(3000);
  const [taxaMensal, setTaxaMensal] = useState(5);
  const [pagamento, setPagamento] = useState(500);

  const planejamento = useMemo(() => {
    const saldo = renda - fixas - variaveis;
    return {
      saldo,
      gastos: fixas + variaveis,
      percentual: renda > 0 ? Math.max(0, Math.min(100, (saldo / renda) * 100)) : 0,
    };
  }, [renda, fixas, variaveis]);

  const investimento = useMemo(() => {
    const meses = Math.max(1, Math.floor(prazo));
    const mensal = (1 + taxaAnual / 100) ** (1 / 12) - 1;
    const fator = (1 + mensal) ** meses;
    const saldo = capital * fator + (mensal ? aporte * (fator - 1) / mensal : aporte * meses);
    return { saldo, total: capital + aporte * meses, meses };
  }, [capital, aporte, taxaAnual, prazo]);

  const divida = useMemo(() => {
    let saldo = Math.max(0, saldoDevedor);
    let jurosTotal = 0;
    let meses = 0;
    let ultimaParcela = 0;
    const taxa = Math.max(0, taxaMensal) / 100;
    const parcela = Math.max(0, pagamento);
    if (saldo > 0 && parcela > saldo * taxa) {
      while (saldo > 0 && meses < 1200) {
        const juros = saldo * taxa;
        const devido = saldo + juros;
        ultimaParcela = Math.min(parcela, devido);
        saldo = Math.max(0, devido - ultimaParcela);
        jurosTotal += juros;
        meses += 1;
      }
    }
    return { meses, juros: jurosTotal, ultimaParcela };
  }, [saldoDevedor, taxaMensal, pagamento]);

  const escolherAba = (id) => {
    setAba(id);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  return (
    <main className="finance-app">
      <header className="finance-header">
        <a className="finance-brand" href="#inicio" aria-label="Finora, início">
          <span className="finance-brand-mark"><Leaf size={19} /></span>
          <span>finora<span className="finance-brand-dot">.</span></span>
        </a>
        <nav className="finance-header-links" aria-label="Navegação principal">
          <a href="#trilhas">Sua jornada</a>
          <a href="#sobre">Sobre o app</a>
        </nav>
        <span className="finance-header-badge"><span /> Educação financeira</span>
      </header>

      <section className="finance-hero" id="inicio">
        <div className="finance-hero-copy">
          <div className="finance-kicker"><Sparkles size={14} /> SUA VIDA FINANCEIRA, COM MAIS CLAREZA</div>
          <h1>Dinheiro bem cuidado.<br /><span>Futuro mais leve.</span></h1>
          <p>Pequenos passos, escolhas conscientes e um plano que faz sentido para você. Comece por onde está.</p>
          <button className="finance-primary-button" onClick={() => escolherAba('planejamento')}>
            Montar meu plano <ArrowRight size={17} />
          </button>
          <div className="finance-hero-note"><ShieldCheck size={15} /> Seus dados ficam só nesta sessão.</div>
        </div>
        <div className="finance-hero-art" aria-label="Ilustração de crescimento financeiro">
          <div className="finance-art-orbit finance-art-orbit-one" />
          <div className="finance-art-orbit finance-art-orbit-two" />
          <div className="finance-art-sun" />
          <div className="finance-art-card">
            <div className="finance-art-card-top"><span>SEU PROGRESSO</span><span className="finance-art-status"><span /> EM MOVIMENTO</span></div>
            <div className="finance-art-value">+12,8<span>%</span></div>
            <div className="finance-art-caption"><ArrowUpRight size={15} /> Um passo de cada vez</div>
            <div className="finance-chart">
              <span style={{ height: '27%' }} /><span style={{ height: '38%' }} />
              <span style={{ height: '32%' }} /><span style={{ height: '53%' }} />
              <span style={{ height: '46%' }} /><span style={{ height: '67%' }} />
              <span style={{ height: '57%' }} /><span style={{ height: '82%' }} />
              <span style={{ height: '72%' }} /><span style={{ height: '100%' }} />
            </div>
            <div className="finance-chart-labels"><span>JAN</span><span>JUN</span><span>DEZ</span></div>
          </div>
          <div className="finance-float-card"><span className="finance-float-icon"><PiggyBank size={17} /></span><span><b>Hábitos que crescem</b><small>Seu futuro agradece</small></span><Check className="finance-float-check" size={16} /></div>
          <div className="finance-art-leaf finance-art-leaf-one" /><div className="finance-art-leaf finance-art-leaf-two" />
          <div className="finance-art-ground" />
          <div className="finance-hero-index">01 <span /> 03</div>
        </div>
      </section>

      <section className="finance-dashboard" id="trilhas">
        <div className="finance-section-heading">
          <div>
            <div className="finance-kicker">UM BOM COMEÇO É SABER ONDE VOCÊ ESTÁ</div>
            <h2>Seu dinheiro, <span>seu caminho.</span></h2>
          </div>
          <p>Explore as trilhas e experimente os simuladores<br />com valores que fazem sentido para você.</p>
        </div>

        <div className="finance-tab-list" role="tablist" aria-label="Trilhas financeiras">
          {secoes.map(({ id, label, icon, numero }) => (
            <button
              key={id}
              className={`finance-tab${aba === id ? ' is-active' : ''}`}
              onClick={() => setAba(id)}
              role="tab"
              aria-selected={aba === id}
              aria-controls={`panel-${id}`}
              id={`tab-${id}`}
            >
              <span className="finance-tab-icon">{icon}</span>
              <span className="finance-tab-number">{numero}</span>
              <span className="finance-tab-label">{label}</span>
              <ArrowRight className="finance-tab-arrow" size={16} />
            </button>
          ))}
        </div>

        {aba === 'planejamento' && (
          <section className="finance-content" role="tabpanel" id="panel-planejamento" aria-labelledby="tab-planejamento">
            <div className="finance-content-intro">
              <span className="finance-eyebrow">TRILHA 01 · PLANEJAMENTO</span>
              <h3>O primeiro passo é <span>organizar.</span></h3>
              <p>Entenda para onde seu dinheiro vai e encontre espaço para o que realmente importa.</p>
              <div className="finance-tip"><CircleHelp size={17} /><span><b>Dica prática</b> Anote seus gastos por algumas semanas. O que a gente acompanha, consegue melhorar.</span></div>
            </div>
            <AppCard icon={<Wallet size={19} strokeWidth={1.8} />} eyebrow="SIMULADOR MENSAL" title="Seu mês em equilíbrio" description="Preencha seus valores e veja um retrato simples do orçamento.">
              <div className="finance-fields">
                <Campo label="Renda líquida mensal" prefixo="R$" value={renda} onChange={setRenda} />
                <Campo label="Despesas fixas" prefixo="R$" value={fixas} onChange={setFixas} />
                <Campo label="Despesas variáveis" prefixo="R$" value={variaveis} onChange={setVariaveis} />
              </div>
              <div className="finance-result">
                <div className="finance-result-top"><span>Saldo do mês</span><span className={planejamento.saldo >= 0 ? 'finance-positive' : 'finance-negative'}>{planejamento.saldo >= 0 ? <ArrowUpRight size={14} /> : <ArrowDownRight size={14} />}{planejamento.saldo >= 0 ? 'Dentro do planejado' : 'Atenção ao orçamento'}</span></div>
                <strong className={planejamento.saldo < 0 ? 'finance-negative-text' : ''}>{moeda.format(planejamento.saldo)}</strong>
                <div className="finance-progress"><span style={{ width: `${planejamento.percentual}%` }} /></div>
                <div className="finance-result-foot"><span>Despesas: {moeda.format(planejamento.gastos)}</span><span>{planejamento.percentual.toFixed(0)}% livre</span></div>
              </div>
            </AppCard>
          </section>
        )}

        {aba === 'investimentos' && (
          <section className="finance-content" role="tabpanel" id="panel-investimentos" aria-labelledby="tab-investimentos">
            <div className="finance-content-intro">
              <span className="finance-eyebrow">TRILHA 02 · INVESTIMENTOS</span>
              <h3>Deixe o tempo <span>trabalhar.</span></h3>
              <p>Descubra como constância e horizonte de tempo podem ajudar na construção dos seus objetivos.</p>
              <div className="finance-tip"><CircleHelp size={17} /><span><b>Antes de investir</b> Considere seus objetivos, prazo, liquidez e tolerância a riscos.</span></div>
            </div>
            <AppCard icon={<Landmark size={19} strokeWidth={1.8} />} eyebrow="SIMULADOR DE OBJETIVOS" title="Imagine seu próximo passo" description="Uma estimativa didática, com taxa constante e aportes no fim de cada mês.">
              <div className="finance-fields finance-fields-two">
                <Campo label="Valor inicial" prefixo="R$" value={capital} onChange={setCapital} />
                <Campo label="Aporte mensal" prefixo="R$" value={aporte} onChange={setAporte} />
                <Campo label="Taxa anual estimada" value={taxaAnual} onChange={setTaxaAnual} sufixo="%" />
                <Campo label="Período" value={prazo} onChange={setPrazo} min={1} step="1" sufixo="meses" />
              </div>
              <div className="finance-result finance-investment-result">
                <div className="finance-result-top"><span>Saldo estimado</span><span className="finance-positive"><Sparkles size={13} /> SIMULAÇÃO</span></div>
                <strong>{moeda.format(investimento.saldo)}</strong>
                <div className="finance-investment-breakdown"><span><i className="finance-dot-invested" /> Total investido <b>{moeda.format(investimento.total)}</b></span><span><i className="finance-dot-growth" /> Crescimento estimado <b>{moeda.format(investimento.saldo - investimento.total)}</b></span></div>
              </div>
            </AppCard>
          </section>
        )}

        {aba === 'dividas' && (
          <section className="finance-content" role="tabpanel" id="panel-dividas" aria-labelledby="tab-dividas">
            <div className="finance-content-intro">
              <span className="finance-eyebrow">TRILHA 03 · ENDIVIDAMENTOS</span>
              <h3>Retome o controle, <span>sem culpa.</span></h3>
              <p>Conhecer o custo de uma dívida ajuda você a traçar um plano possível para sair dela.</p>
              <div className="finance-tip"><CircleHelp size={17} /><span><b>Uma ideia</b> Liste saldo, juros e vencimentos. Negociar também pode ser um primeiro passo.</span></div>
            </div>
            <AppCard icon={<CreditCard size={19} strokeWidth={1.8} />} eyebrow="SIMULADOR DE QUITAÇÃO" title="Um plano, mês a mês" description="Veja uma previsão com parcelas fixas e juros compostos mensais.">
              <div className="finance-fields">
                <Campo label="Saldo devedor" prefixo="R$" value={saldoDevedor} onChange={setSaldoDevedor} />
                <Campo label="Juros mensais" value={taxaMensal} onChange={setTaxaMensal} sufixo="%" />
                <Campo label="Pagamento mensal" prefixo="R$" value={pagamento} onChange={setPagamento} />
              </div>
              <div className={`finance-result${divida.meses === 0 ? ' finance-debt-warning' : ''}`}>
                <div className="finance-result-top"><span>{divida.meses ? 'Previsão de quitação' : 'Revise o pagamento mensal'}</span><span className={divida.meses ? 'finance-positive' : 'finance-negative'}>{divida.meses ? 'SIMULAÇÃO' : 'PAGAMENTO INSUFICIENTE'}</span></div>
                <strong>{divida.meses ? `${divida.meses} ${divida.meses === 1 ? 'mês' : 'meses'}` : '—'}</strong>
                {divida.meses > 0 && <div className="finance-investment-breakdown"><span><i className="finance-dot-invested" /> Juros estimados <b>{moeda.format(divida.juros)}</b></span><span><i className="finance-dot-growth" /> Última parcela <b>{moeda.format(divida.ultimaParcela)}</b></span></div>}
                {divida.meses === 0 && <div className="finance-result-foot"><span>A parcela precisa superar os juros mensais para reduzir o saldo.</span></div>}
              </div>
            </AppCard>
          </section>
        )}

        <div className="finance-bottom-note"><ShieldCheck size={16} /><span>Este é um espaço de aprendizado. Simulações são estimativas educativas e não substituem orientação financeira profissional.</span></div>
      </section>

      <footer className="finance-footer" id="sobre">
        <a className="finance-brand" href="#inicio"><span className="finance-brand-mark"><Leaf size={17} /></span><span>finora<span className="finance-brand-dot">.</span></span></a>
        <span>Mais clareza hoje. Mais possibilidades amanhã.</span>
        <span>EDUCAÇÃO FINANCEIRA PESSOAL · 2026</span>
      </footer>
    </main>
  );
}
