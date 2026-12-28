# Simulador de finanças

Aplicativo de educação financeira pessoal com ferramentas para planejamento financeiro, investimentos e endividamentos.

## Aplicativo desktop em Python

O programa desktop usa apenas a biblioteca padrão do Python, incluindo Tkinter:

```bash
python educacao_financeira.py
```

No Windows, também é possível gerar um executável `.exe` com PyInstaller:

```bash
python -m pip install pyinstaller
pyinstaller --onefile --windowed educacao_financeira.py
```

O executável será criado em `dist/educacao_financeira.exe`.

Para executar os testes das calculadoras:

```bash
python -m unittest -v
```

## Aplicação web

A aplicação web React existente continua disponível. Para executá-la em desenvolvimento:

```bash
npm install
npm run dev
```

### Publicação no GitHub Pages

O workflow `.github/workflows/deploy-pages.yml` publica a aplicação quando há alterações na branch `main`. No GitHub, habilite **Settings → Pages → Build and deployment → Source: GitHub Actions**. Após enviar as alterações para `main` e o workflow concluir, o simulador ficará disponível em:

`https://ramaandrade.github.io/simulador-financas/#/financas-pessoais`

As simulações do aplicativo são educativas e não constituem recomendação financeira nem garantia de resultados.
