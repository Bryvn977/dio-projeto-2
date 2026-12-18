# Simulação educacional de Ransomware e Keylogger com Python

**Projeto de estudo — DIO | Cibersegurança**  
**Estudante:** Bryan Fernandes

## Sobre o projeto

Este repositório reúne um estudo sobre ransomware e keyloggers, com foco na compreensão dos impactos, na criptografia legítima, na detecção de comportamentos suspeitos e nas estratégias de defesa.

O desafio permite adaptar os exercícios ou documentar os aprendizados. A abordagem escolhida utiliza modelos e dados artificiais, executados localmente, sem acessar o teclado real, criptografar arquivos pessoais, modificar o sistema, ocultar processos ou enviar informações pela Internet. O objetivo é estudar os conceitos, não produzir malware funcional.

## Objetivos

- Compreender os riscos de ransomware e keylogger.
- Diferenciar criptografia legítima do uso indevido da criptografia.
- Modelar a indisponibilidade de dados e a recuperação de registros fictícios.
- Representar a captura de dados por meio de eventos previamente definidos.
- Desenvolver regras de detecção e avaliar seus erros.
- Documentar medidas de prevenção, contenção e recuperação.
- Utilizar Python e GitHub como ferramentas de aprendizado e portfólio.

## 1. Fundamentos de segurança

| Ameaça | Descrição | Principal impacto |
|---|---|---|
| Ransomware | Malware que pode restringir o acesso a informações para extorquir a vítima; alguns casos envolvem também roubo de dados. | Disponibilidade; eventualmente confidencialidade. |
| Keylogger | Mecanismo que registra teclas digitadas sem autorização, podendo capturar informações confidenciais. | Confidencialidade. |

O uso de criptografia não é malicioso por si só: a mesma tecnologia protege dados em aplicações legítimas. O contexto, o consentimento, a gestão de chaves e a intenção distinguem o uso defensivo da restrição indevida de acesso.

No MITRE ATT&CK, a criptografia de dados para causar impacto é classificada como [T1486](https://attack.mitre.org/techniques/T1486/), enquanto o registro indevido de teclas corresponde à técnica [T1056.001](https://attack.mitre.org/techniques/T1056/001/).

## 2. Ambiente e limites do exercício

| Item | Finalidade |
|---|---|
| Python 3 | Implementação dos experimentos e testes automatizados. |
| Cryptography / Fernet | Exercício separado de criptografia simétrica autenticada de mensagem fixa. |
| JSON | Definição e leitura de cenários artificiais. |
| CSV | Registro dos resultados de classificação. |
| unittest | Validação automatizada dos resultados. |

O código foi executado em Python 3.12 com Cryptography 50.0.0, sem necessidade de máquinas virtuais ou serviços externos. Não são utilizadas bibliotecas para coletar entradas do sistema, ocultar processos ou enviar e-mails. Uma futura análise de amostras de malware real exigiria infraestrutura especializada, isolamento, autorização e procedimentos adequados; isso não integra o projeto.

## 3. Ransomware — estudo de impacto e criptografia

### 3.1 Experimento de criptografia legítima

A biblioteca Cryptography oferece Fernet, um mecanismo de criptografia simétrica autenticada. A mesma chave é necessária para cifrar e recuperar a mensagem; dados inválidos ou uma chave incorreta são rejeitados.

O módulo [criptografia_demo.py](src/criptografia_demo.py) executa três verificações sobre uma mensagem fixa criada em memória:

1. Confere se o resultado cifrado é diferente da mensagem original.
2. Descriptografa a mensagem e compara com o conteúdo de origem.
3. Confirma que uma chave diferente não consegue recuperar a mensagem.

A chave e o resultado cifrado existem apenas durante a execução. Não há leitura, criptografia ou alteração de arquivos do computador.

### 3.2 Modelo de indisponibilidade e recuperação

O efeito sobre a disponibilidade é representado por três identificadores fictícios em um dicionário Python. Nenhum identificador é um caminho no disco.

```mermaid
flowchart LR
    A[3 registros disponíveis] --> B[3 estados de indisponibilidade simulada]
    B --> C[Alerta educacional]
    C --> D[3 estados restaurados]
```

O modelo demonstra a mudança conceitual do estado de disponibilidade e gera um aviso local explicitamente identificado como simulação, sem solicitação de dinheiro. A restauração é uma cópia do estado inicial, e não um mecanismo real de recuperação de arquivos.

**Evidências:** [disponibilidade.json](resultados/disponibilidade.json) e [aviso-simulado.txt](resultados/aviso-simulado.txt).

## 4. Keylogger — estudo de captura de dados

Um keylogger real pode coletar dados digitados sem consentimento. Isso expõe credenciais, mensagens e outras informações sensíveis. A identificação de programas que acessam entradas do usuário depende do contexto, porque aplicações legítimas também podem precisar de acesso ao teclado.

Neste exercício, o módulo [modelos.py](src/modelos.py) representa quatro eventos de teclado inventados e escreve, mediante o executor, um arquivo textual de evidência local. Não há escuta de teclado, acesso a dispositivos, coleta em segundo plano, persistência ou envio de dados.

```mermaid
flowchart LR
    A[Eventos artificiais] --> B[Registro local de demonstração]
    B --> C[Análise defensiva]
    C --> D[Alerta e resposta]
```

### Furtividade e exfiltração: reflexão defensiva

Malwares podem tentar esconder sua presença e transferir dados sem autorização. A defesa deve observar processos inesperados, permissões de entrada, arquivos incomuns e conexões de saída incompatíveis com a função da aplicação. O envio externo é apenas representado no registro como hipótese; nenhuma mensagem é enviada, nenhum servidor SMTP é configurado e nenhuma técnica de evasão é implementada.

**Evidência:** [registro-ficticio.txt](resultados/registro-ficticio.txt).

## 5. Detectando comportamentos suspeitos

Foram criados seis cenários rotulados em [cenarios.json](dados/cenarios.json). Cada um contém sinais inventados e uma classificação esperada.

O detector trabalha exclusivamente com rótulos do conjunto de dados. As regras didáticas relacionam:
- múltiplas alterações acompanhadas de um aviso de incidente;
- sinais combinados de acesso a entradas, registro e tentativa de saída de dados.

Os rótulos não correspondem a observações reais do sistema. Os limiares são escolhas ilustrativas, não regras de produção nem resultados de um antivírus.

## 6. Como executar

Requisitos: Python 3 com pip. Na pasta do repositório, instale a dependência:

```bash
python -m pip install -r requirements.txt
```

Execute os modelos e a classificação:

```bash
python executar.py
```

Rode os testes automatizados:

```bash
python -m unittest discover -s tests -v
```

No Windows, use `py` no lugar de `python` se necessário; no Linux, use `python3`.

Os resultados são gravados em `resultados/`. A única escrita é a geração de relatórios de demonstração nessa pasta, e não há conexão de rede durante a execução do projeto (a instalação inicial da dependência pode requerer Internet).

## 7. Resultados obtidos

| Verificação | Resultado observado |
|---|---|
| Mensagem de teste cifrada | Confirmada |
| Mensagem recuperada corretamente | Confirmada |
| Chave incorreta rejeitada | Confirmada |
| Registros fictícios restaurados | 3 de 3 |
| Eventos de teclado artificiais registrados | 4 |
| Envio externo | Não realizado |
| Testes automatizados | 8 aprovados |

### Matriz de confusão do detector

| Classificação esperada | Detectado como suspeito | Classificado como normal |
|---|---:|---:|
| Suspeito | 2 (verdadeiros positivos) | 1 (falso negativo) |
| Normal | 1 (falso positivo) | 2 (verdadeiros negativos) |

A acurácia foi de 4/6, ou **66,7%**, exclusivamente no conjunto artificial de seis cenários. A precisão e a sensibilidade também foram de 2/3. Esses números não medem a eficácia de uma solução real.

O falso positivo foi o cenário de manutenção com aviso de teste: a regra não distingue a atividade autorizada do incidente. O falso negativo foi o cenário de captura suspeita com sinais incompletos: a combinação esperada não estava integralmente presente.

O exercício demonstra a importância de correlacionar sinais, considerar aplicações autorizadas e evitar confiar exclusivamente em uma regra.

As saídas realmente produzidas durante a preparação do projeto estão em [execucao.txt](resultados/execucao.txt), [testes.txt](resultados/testes.txt) e [classificacao.csv](resultados/classificacao.csv).

## 8. Prevenção e resposta

| Controle | Contribuição |
|---|---|
| Antivírus e EDR | Detecção e resposta a atividades anômalas em endpoints. |
| Firewall e segmentação | Redução de conexões indevidas e limitação da propagação. |
| Backups isolados e testados | Recuperação de dados sem depender da infraestrutura comprometida. |
| Atualizações | Correção de vulnerabilidades de software e sistemas operacionais. |
| Privilégio mínimo | Redução das permissões disponíveis a programas e usuários. |
| Sandboxing | Separação de aplicações ou atividades suspeitas de dados e recursos críticos. |
| MFA e proteção de credenciais | Redução do impacto de senhas comprometidas. Não impede toda captura de dados ou abuso de sessões. |
| Conscientização | Identificação de anexos suspeitos, downloads não confiáveis e tentativas de engenharia social. |

Em incidentes reais, é fundamental comunicar a equipe responsável, isolar sistemas afetados de maneira coordenada, preservar evidências e recuperar os serviços a partir de fontes confiáveis. Em suspeita de keylogger, a troca de senhas e a revogação de sessões devem ser feitas a partir de um dispositivo confiável, após orientação da equipe de segurança.

O [guia defensivo](docs/defesa.md) reúne medidas práticas e um roteiro de resposta.

## 9. Estrutura do projeto

```text
.
├── README.md
├── executar.py
├── requirements.txt
├── .gitignore
├── src/
│   ├── criptografia_demo.py
│   └── modelos.py
├── dados/
│   └── cenarios.json
├── tests/
│   └── test_simulacoes.py
├── resultados/
│   ├── aviso-simulado.txt
│   ├── classificacao.csv
│   ├── disponibilidade.json
│   ├── execucao.txt
│   ├── registro-ficticio.txt
│   └── testes.txt
├── docs/
│   └── defesa.md
└── images/
    └── README.md
```

## 10. Conclusão

O estudo evidencia riscos distintos: a indisponibilidade dos dados no ransomware e a exposição de informações no keylogger. Também demonstra que a criptografia tem aplicações legítimas e que mecanismos de detecção exigem análise contextual.

A atividade foi adaptada para permitir aprendizado reproduzível sem colocar sistemas ou dados em risco. Os resultados se limitam aos experimentos de criptografia em memória e aos modelos artificiais; não são evidências de execução de malware, captura real de teclas ou envio de dados.

## Uso ético

Projeto exclusivamente educacional e defensivo. Respeite a privacidade, a autorização e o escopo dos ambientes de teste. Não utilize códigos de malware, credenciais reais ou dados de terceiros em repositórios públicos.

## Referências

- [Python — documentação oficial](https://docs.python.org/3/)
- [Python — unittest](https://docs.python.org/3/library/unittest.html)
- [Cryptography — Fernet](https://cryptography.io/en/latest/fernet/)
- [MITRE ATT&CK — T1486](https://attack.mitre.org/techniques/T1486/)
- [MITRE ATT&CK — T1056.001](https://attack.mitre.org/techniques/T1056/001/)
- [CISA e parceiros — StopRansomware Guide](https://www.ic3.gov/CSA/2023/231019.pdf)
- [NIST — Ransomware Risk Management](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8374r1.pdf)
- [DIO — material indicado no desafio](https://hermes.dio.me/files/assets/650964f8-ee9d-411f-8b6b-bcbb2c66177e.pdf)
