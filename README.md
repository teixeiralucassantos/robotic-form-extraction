# Robotic Form Extraction

Robô de extração de campos de documentos semiestruturados (estilo RPA:
UiPath/Power Automate), com **validação declarativa** e **exportação
para formato de importação em lote** de um sistema legado/ERP — o
padrão clássico de automação "ler documento não estruturado → validar →
gravar no sistema de registro", só que sem interface gráfica nenhuma
para automatizar: direto na extração e transformação do dado.

## Problema resolvido

Ferramentas de RPA tradicionais automatizam cliques numa tela para
"digitar" dados extraídos manualmente. Este projeto ataca a parte que
realmente importa e é reaproveitável: um **template de extração**
declarativo por tipo de documento (campo, padrão de busca,
obrigatoriedade, transformação, validação), que roda sobre o texto do
documento sem depender de nenhuma interface — e que gera, ao final, o
arquivo exatamente no formato de largura fixa que um sistema de
importação em lote (ex.: um ERP estilo SAP) espera receber.

## Funcionalidades

- **Templates de extração declarativos** (`templates.py`): cada campo
  tem um regex, se é obrigatório, uma transformação (`transforms.py`:
  decimal brasileiro, data dd/mm/aaaa, limpeza de dígitos) e
  validadores (`validators.py`: não-vazio, intervalo numérico, regex).
- **Extração tolerante a falha** (`extractor.py`): um documento
  malformado nunca derruba o processo — cada erro de campo é
  registrado, e o chamador decide o que fazer com um documento que
  falhou.
- **Mapeamento para o esquema de destino** (`mapping.py`): renomeia e
  formata os campos extraídos para os nomes e formatos que o sistema de
  destino espera.
- **Exportação em largura fixa** (`batch_writer.py`): grava um arquivo
  de importação em lote, levantando um erro claro se algum valor
  exceder a largura configurada da coluna (em vez de truncar
  silenciosamente um dado financeiro).
- **Pipeline completo e CLI** (`pipeline.py`, `cli.py`): processa um
  lote de documentos, separa sucesso de falha, e produz um relatório de
  reconciliação.

## Arquitetura

```
src/form_extraction/
├── transforms.py        # conversao de texto bruto para tipos Python
├── validators.py          # validadores reutilizaveis
├── templates.py              # definicao declarativa dos campos a extrair
├── extractor.py                  # aplica o template a um texto
├── mapping.py                       # renomeia/formata para o esquema de saida
├── batch_writer.py                     # exporta para arquivo de largura fixa
├── pipeline.py                            # orquestra o lote inteiro
├── templates_catalog.py                      # exemplo pronto: nota fiscal
└── cli.py                                       # interface de linha de comando
```

Zero dependências de runtime.

## Instalação

```bash
pip install -r requirements.txt
```

## Uso

```bash
python -m form_extraction.cli --input-dir ./notas --output ./importacao.txt
```

Cada arquivo `.txt` em `./notas` é tratado como uma nota fiscal simples
(template de exemplo embutido). A saída é um arquivo de largura fixa
pronto para importação, mais um relatório JSON com o total processado,
sucesso, falha e o detalhe de erro de cada documento que falhou.

Exemplo de nota fiscal reconhecida pelo template embutido:

```
Nota Fiscal: 123456
CNPJ: 12.345.678/0001-90
Data de Emissao: 10/03/2024
Valor Total: R$ 1.250,90
```

## Testes

```bash
pytest
```

Os testes cobrem cada transformação e validador com valores conhecidos,
a extração com campo obrigatório ausente, falha de transformação e
falha de validação tratadas como erros (nunca como exceção que derruba o
processo), a exportação de largura fixa inclusive o caso de um valor que
excede a coluna configurada, e o pipeline e o CLI de ponta a ponta com
uma mistura real de documento válido e inválido no mesmo lote.

## Limitações conhecidas

- O template embutido no CLI cobre um único layout de documento (nota
  fiscal simples); outros layouts exigem escrever um novo
  `ExtractionTemplate` em Python e trocá-lo em `templates_catalog.py`.
- Extração por regex assume que o texto já está em formato legível
  (não faz OCR); para documentos escaneados, combine com um pipeline de
  OCR antes desta etapa.

## Licença

MIT — ver [LICENSE](LICENSE).
