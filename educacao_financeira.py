"""Aplicativo desktop educativo de finanças pessoais."""

import math
import tkinter as tk
from tkinter import messagebox, ttk


def calcular_planejamento(renda, despesas_fixas, despesas_variaveis):
    """Calcula o saldo mensal e a parcela da renda que sobra."""
    if renda <= 0:
        raise ValueError("A renda mensal deve ser maior que zero.")
    if despesas_fixas < 0 or despesas_variaveis < 0:
        raise ValueError("As despesas não podem ser negativas.")

    saldo = renda - despesas_fixas - despesas_variaveis
    return {
        "saldo": saldo,
        "percentual_livre": saldo / renda * 100,
        "total_despesas": despesas_fixas + despesas_variaveis,
    }


def calcular_investimento(valor_inicial, aporte_mensal, taxa_anual, meses):
    """Estima o saldo com taxa efetiva anual e aportes no fim de cada mês."""
    if valor_inicial < 0 or aporte_mensal < 0:
        raise ValueError("O capital inicial e o aporte não podem ser negativos.")
    if taxa_anual < 0:
        raise ValueError("A taxa anual não pode ser negativa.")
    if meses <= 0:
        raise ValueError("O prazo deve ser de pelo menos um mês.")

    taxa_mensal = (1 + taxa_anual / 100) ** (1 / 12) - 1
    fator = (1 + taxa_mensal) ** meses
    saldo = valor_inicial * fator
    if taxa_mensal:
        saldo += aporte_mensal * (fator - 1) / taxa_mensal
    else:
        saldo += aporte_mensal * meses

    total_aportado = valor_inicial + aporte_mensal * meses
    return {
        "saldo": saldo,
        "total_aportado": total_aportado,
        "rendimento_estimado": saldo - total_aportado,
    }


def calcular_quitacao_divida(saldo_devedor, taxa_mensal, pagamento_mensal):
    """Simula pagamentos mensais fixos, capitalizando juros mensalmente."""
    if saldo_devedor <= 0:
        raise ValueError("O saldo da dívida deve ser maior que zero.")
    if taxa_mensal < 0:
        raise ValueError("A taxa mensal não pode ser negativa.")
    if pagamento_mensal <= 0:
        raise ValueError("O pagamento mensal deve ser maior que zero.")

    saldo = round(saldo_devedor, 2)
    juros_iniciais = round(saldo * taxa_mensal / 100, 2)
    if pagamento_mensal <= juros_iniciais:
        raise ValueError(
            "O pagamento precisa superar os juros do primeiro mês para reduzir a dívida."
        )

    total_pago = 0
    total_juros = 0
    meses = 0
    while saldo > 0 and meses < 1200:
        juros = round(saldo * taxa_mensal / 100, 2)
        valor_devido = saldo + juros
        pagamento = min(pagamento_mensal, valor_devido)
        saldo = round(valor_devido - pagamento, 2)
        total_pago += pagamento
        total_juros += juros
        meses += 1

    if saldo > 0:
        raise ValueError("Com esses valores, a simulação excede 100 anos.")

    return {
        "meses": meses,
        "total_pago": total_pago,
        "total_juros": total_juros,
        "ultima_parcela": pagamento,
    }


def ler_numero(valor, nome):
    """Aceita valores simples ou no formato brasileiro, como 1.234,56."""
    texto = valor.strip().replace("R$", "").replace(" ", "")
    if not texto:
        raise ValueError(f"Preencha o campo “{nome}”.")
    if "," in texto:
        texto = texto.replace(".", "").replace(",", ".")
    try:
        numero = float(texto)
    except ValueError as erro:
        raise ValueError(f"Informe um número válido para “{nome}”.") from erro
    if not math.isfinite(numero):
        raise ValueError(f"Informe um número válido para “{nome}”.")
    return numero


def formatar_moeda(valor):
    valor_formatado = f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {valor_formatado}"


class AplicativoFinancas:
    def __init__(self, root):
        self.root = root
        self.root.title("Finanças em foco | Educação financeira pessoal")
        self.root.geometry("940x720")
        self.root.minsize(760, 620)
        self.configurar_estilos()
        self.criar_interface()

    def configurar_estilos(self):
        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("TFrame", background="#f5f7fb")
        estilo.configure("TLabel", background="#f5f7fb", foreground="#17243a", font=("Segoe UI", 10))
        estilo.configure("Title.TLabel", font=("Segoe UI", 22, "bold"), foreground="#102a43")
        estilo.configure("Subtitle.TLabel", foreground="#52647a", font=("Segoe UI", 10))
        estilo.configure("Result.TLabel", font=("Segoe UI", 12), foreground="#155e4b")
        estilo.configure("TNotebook", background="#f5f7fb", borderwidth=0)
        estilo.configure("TNotebook.Tab", padding=(18, 11), font=("Segoe UI", 10, "bold"))
        estilo.map("TNotebook.Tab", background=[("selected", "#ffffff")])
        estilo.configure("TButton", font=("Segoe UI", 10, "bold"), padding=(12, 9))
        estilo.configure("Accent.TButton", background="#147d64", foreground="#ffffff")
        estilo.map("Accent.TButton", background=[("active", "#0f654f")])
        estilo.configure("TLabelframe", background="#ffffff", bordercolor="#dce4ee")
        estilo.configure("TLabelframe.Label", background="#ffffff", foreground="#102a43", font=("Segoe UI", 11, "bold"))
        estilo.configure("Card.TFrame", background="#ffffff")
        estilo.configure("Card.TLabel", background="#ffffff")
        estilo.configure("CardTitle.TLabel", background="#ffffff", foreground="#102a43", font=("Segoe UI", 14, "bold"))
        estilo.configure("Hint.TLabel", background="#ffffff", foreground="#52647a", wraplength=310)
        estilo.configure("TEntry", padding=8)

    def criar_interface(self):
        container = ttk.Frame(self.root, padding=(28, 22))
        container.pack(fill="both", expand=True)
        ttk.Label(container, text="Finanças em foco", style="Title.TLabel").pack(anchor="w")
        ttk.Label(
            container,
            text="Aprenda, simule cenários e tome decisões com mais clareza.",
            style="Subtitle.TLabel",
        ).pack(anchor="w", pady=(3, 18))

        abas = ttk.Notebook(container)
        abas.pack(fill="both", expand=True)
        self.criar_aba_planejamento(abas)
        self.criar_aba_investimentos(abas)
        self.criar_aba_dividas(abas)

        ttk.Label(
            container,
            text="Simulações educativas; resultados não são garantia nem recomendação financeira.",
            style="Subtitle.TLabel",
        ).pack(anchor="w", pady=(14, 0))

    def criar_aba(self, abas, titulo, explicacao):
        aba = ttk.Frame(abas, padding=20)
        abas.add(aba, text=titulo)
        ttk.Label(aba, text=explicacao, style="Subtitle.TLabel", wraplength=800).pack(
            anchor="w", pady=(0, 16)
        )
        corpo = ttk.Frame(aba)
        corpo.pack(fill="both", expand=True)
        corpo.columnconfigure(0, weight=1)
        corpo.columnconfigure(1, weight=1)
        return corpo

    def criar_cartao(self, corpo, coluna, titulo, texto, linha=0):
        cartao = ttk.LabelFrame(corpo, text=titulo, padding=18)
        cartao.grid(row=linha, column=coluna, sticky="nsew", padx=(0, 9) if coluna == 0 else (9, 0))
        ttk.Label(cartao, text=texto, style="Hint.TLabel").pack(anchor="w", pady=(2, 12))
        return cartao

    def adicionar_campo(self, pai, rotulo, valor, linha):
        ttk.Label(pai, text=rotulo).grid(row=linha, column=0, sticky="w", pady=(7, 4))
        campo = ttk.Entry(pai, width=24)
        campo.insert(0, valor)
        campo.grid(row=linha, column=1, sticky="ew", padx=(10, 0), pady=(7, 4))
        pai.columnconfigure(1, weight=1)
        return campo

    def ler_campo(self, campo, rotulo):
        return ler_numero(campo.get(), rotulo)

    def mostrar_erro(self, erro):
        messagebox.showerror("Confira os dados", str(erro), parent=self.root)

    def criar_aba_planejamento(self, abas):
        corpo = self.criar_aba(
            abas,
            "Planejamento",
            "Organize o mês, compare entradas e despesas e descubra quanto sobra.",
        )
        formulario = self.criar_cartao(
            corpo,
            0,
            "Seu mês",
            "Use valores mensais. Se as despesas superarem a renda, o saldo ficará negativo.",
        )
        campos_frame = ttk.Frame(formulario, style="Card.TFrame")
        campos_frame.pack(fill="x")
        campos = [
            self.adicionar_campo(campos_frame, "Renda líquida", "5000", 0),
            self.adicionar_campo(campos_frame, "Despesas fixas", "2200", 1),
            self.adicionar_campo(campos_frame, "Despesas variáveis", "1300", 2),
        ]
        resultado = ttk.Label(
            formulario,
            text="Preencha seus valores e gere um resumo do mês.",
            style="Result.TLabel",
            wraplength=320,
            justify="left",
        )
        resultado.pack(anchor="w", pady=(16, 8))

        def calcular():
            try:
                dados = calcular_planejamento(
                    *(self.ler_campo(campo, nome) for campo, nome in zip(
                        campos, ("renda líquida", "despesas fixas", "despesas variáveis")
                    ))
                )
                resultado.config(
                    text=(
                        f"Saldo mensal: {formatar_moeda(dados['saldo'])}\n"
                        f"Despesas: {formatar_moeda(dados['total_despesas'])}\n"
                        f"Saldo em relação à renda: {dados['percentual_livre']:.1f}%"
                    )
                )
            except ValueError as erro:
                self.mostrar_erro(erro)

        ttk.Button(formulario, text="Ver meu resumo", style="Accent.TButton", command=calcular).pack(
            anchor="w", pady=(4, 0)
        )
        orientacao = self.criar_cartao(
            corpo,
            1,
            "Como começar",
            "Um orçamento é um plano para o dinheiro que entra e sai. Anote os gastos por categoria "
            "e reveja os valores ao longo do mês.",
        )
        ttk.Label(
            orientacao,
            text="Próximos passos\n\n"
            "• Separe necessidades, desejos e compromissos.\n"
            "• Planeje uma reserva para imprevistos.\n"
            "• Defina metas realistas e acompanhe o progresso.",
            style="Hint.TLabel",
        ).pack(anchor="w")

    def criar_aba_investimentos(self, abas):
        corpo = self.criar_aba(
            abas,
            "Investimentos",
            "Explore como o tempo, os aportes e uma taxa hipotética podem afetar o saldo acumulado.",
        )
        formulario = self.criar_cartao(
            corpo,
            0,
            "Simule um objetivo",
            "Taxa efetiva anual estimada; os aportes são considerados no fim de cada mês.",
        )
        campos_frame = ttk.Frame(formulario, style="Card.TFrame")
        campos_frame.pack(fill="x")
        capital = self.adicionar_campo(campos_frame, "Valor inicial (R$)", "1000", 0)
        aporte = self.adicionar_campo(campos_frame, "Aporte mensal (R$)", "300", 1)
        taxa = self.adicionar_campo(campos_frame, "Taxa anual (%)", "8", 2)
        prazo = self.adicionar_campo(campos_frame, "Prazo (meses)", "36", 3)
        resultado = ttk.Label(
            formulario,
            text="A estimativa aparece aqui após a simulação.",
            style="Result.TLabel",
            wraplength=320,
            justify="left",
        )
        resultado.pack(anchor="w", pady=(16, 8))

        def calcular():
            try:
                prazo_meses = self.ler_campo(prazo, "prazo em meses")
                if not prazo_meses.is_integer():
                    raise ValueError("O prazo deve ser informado em meses inteiros.")
                dados = calcular_investimento(
                    self.ler_campo(capital, "valor inicial"),
                    self.ler_campo(aporte, "aporte mensal"),
                    self.ler_campo(taxa, "taxa anual"),
                    int(prazo_meses),
                )
                resultado.config(
                    text=(
                        f"Saldo estimado: {formatar_moeda(dados['saldo'])}\n"
                        f"Total colocado: {formatar_moeda(dados['total_aportado'])}\n"
                        f"Rendimento estimado: {formatar_moeda(dados['rendimento_estimado'])}"
                    )
                )
            except ValueError as erro:
                self.mostrar_erro(erro)

        ttk.Button(formulario, text="Simular investimento", style="Accent.TButton", command=calcular).pack(
            anchor="w", pady=(4, 0)
        )
        orientacao = self.criar_cartao(
            corpo,
            1,
            "Antes de investir",
            "Investimentos variam em risco, liquidez, prazo e custos. A simulação usa uma taxa constante "
            "e não considera impostos, taxas ou oscilações.",
        )
        ttk.Label(
            orientacao,
            text="Compare alternativas de acordo com seus objetivos e perfil. Retornos passados ou "
            "estimados não garantem resultados futuros; busque fontes confiáveis antes de decidir.",
            style="Hint.TLabel",
        ).pack(anchor="w")

    def criar_aba_dividas(self, abas):
        corpo = self.criar_aba(
            abas,
            "Endividamentos",
            "Compare uma dívida com pagamento mensal fixo e veja o efeito aproximado dos juros.",
        )
        formulario = self.criar_cartao(
            corpo,
            0,
            "Plano de quitação",
            "Informe o saldo atual, a taxa mensal e quanto pretende pagar por mês.",
        )
        campos_frame = ttk.Frame(formulario, style="Card.TFrame")
        campos_frame.pack(fill="x")
        saldo = self.adicionar_campo(campos_frame, "Saldo devedor (R$)", "3000", 0)
        taxa = self.adicionar_campo(campos_frame, "Juros mensais (%)", "5", 1)
        pagamento = self.adicionar_campo(campos_frame, "Pagamento mensal (R$)", "500", 2)
        resultado = ttk.Label(
            formulario,
            text="A previsão de quitação aparece aqui após a simulação.",
            style="Result.TLabel",
            wraplength=320,
            justify="left",
        )
        resultado.pack(anchor="w", pady=(16, 8))

        def calcular():
            try:
                dados = calcular_quitacao_divida(
                    self.ler_campo(saldo, "saldo devedor"),
                    self.ler_campo(taxa, "juros mensais"),
                    self.ler_campo(pagamento, "pagamento mensal"),
                )
                resultado.config(
                    text=(
                        f"Prazo estimado: {dados['meses']} meses\n"
                        f"Total pago: {formatar_moeda(dados['total_pago'])}\n"
                        f"Juros estimados: {formatar_moeda(dados['total_juros'])}\n"
                        f"Última parcela: {formatar_moeda(dados['ultima_parcela'])}"
                    )
                )
            except ValueError as erro:
                self.mostrar_erro(erro)

        ttk.Button(formulario, text="Simular quitação", style="Accent.TButton", command=calcular).pack(
            anchor="w", pady=(4, 0)
        )
        orientacao = self.criar_cartao(
            corpo,
            1,
            "Estratégias possíveis",
            "A taxa e as condições reais variam por contrato. Confirme o custo efetivo total e as regras "
            "de pagamento com a instituição credora.",
        )
        ttk.Label(
            orientacao,
            text="• Liste as dívidas, taxas, parcelas e vencimentos.\n\n"
            "• Priorize entender as dívidas com juros mais altos.\n\n"
            "• Avalie negociar condições que caibam no orçamento.",
            style="Hint.TLabel",
        ).pack(anchor="w")


def main():
    root = tk.Tk()
    AplicativoFinancas(root)
    root.mainloop()


if __name__ == "__main__":
    main()
