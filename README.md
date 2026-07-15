# Agente Antifraude

Um agente de linha de comando que analisa descrições de transações financeiras
e classifica cada uma como **SUSPEITA** ou **NORMAL**, explicando brevemente o
motivo da decisão. Usa a API do Gemini como motor de análise.

## Como rodar

1. Instale as dependências:
- pip install google-genai
2. Configure sua chave da API do Gemini como variável de ambiente `GEMINI_API_KEY` (você pode gerar uma chave em https://aistudio.google.com/apikey)
3. Rode o script: 
- python <nome_do_arquivo>.py

## Como usar

Ao rodar o programa, descreva uma transação em texto livre, por exemplo:
"Descreva a transação: Transferência de R$ 15.000 às 3h da manhã para uma conta nova, nunca usada antes"

O agente responde com a classificação (SUSPEITA ou NORMAL) e uma breve justificativa.

Digite `sair` para encerrar o programa.

## Limitações conhecidas

- Cada transação é analisada de forma isolada — o agente não tem memória de
  transações anteriores nem do histórico de comportamento de uma conta.
- Não há persistência: nada é salvo em disco, todo o progresso se perde ao
  fechar o programa.
- A classificação depende inteiramente do julgamento do modelo, sem regras
  determinísticas ou verificação cruzada com dados reais.

## Possíveis melhorias futuras

- Adicionar memória/histórico, para o agente comparar transações no contexto
  de comportamento passado de uma mesma conta
- Salvar as análises em um arquivo (JSON ou CSV) para consulta posterior
- Permitir análise em lote (múltiplas transações de um arquivo, não só uma por vez)
