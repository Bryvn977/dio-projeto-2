# Guia de defesa e resposta a incidentes

## Prevenção

### Ransomware

- Manter backups versionados, protegidos e isolados; verificar periodicamente se a restauração funciona.
- Manter sistemas atualizados e permitir apenas aplicações autorizadas.
- Limitar privilégios administrativos, segmentar a rede e proteger acessos remotos.
- Monitorar alterações anormais em grande quantidade de dados e falhas de proteção.
- Treinar colaboradores para reconhecer mensagens e anexos suspeitos.

### Keylogger

- Instalar software apenas de origens confiáveis, mantendo a proteção de endpoint ativa.
- Revisar permissões de acesso a entrada do usuário e aplicações instaladas.
- Correlacionar sinais incomuns de acesso a entradas, criação de registros e conexões externas.
- Utilizar MFA, preferencialmente mecanismos resistentes a phishing quando disponíveis.
- Proteger informações confidenciais e reduzir a exposição a programas desconhecidos.

### Sandboxing

A análise deve ocorrer em ambiente isolado, sem compartilhar diretórios pessoais, credenciais ou dispositivos desnecessários. Uma VM não garante isolamento absoluto. Este repositório não exige a execução de amostras maliciosas.

## Resposta em incidente real

| Fase | Ação recomendada |
|---|---|
| Identificação | Registrar sintomas, ativos envolvidos e alertas; comunicar o responsável pela segurança. |
| Contenção | Isolar os sistemas afetados da rede de forma coordenada, evitando a propagação. |
| Preservação | Manter registros e evidências disponíveis para investigação; evitar ações destrutivas improvisadas. |
| Erradicação | Investigar causa e remover componentes comprometidos com orientação especializada. |
| Recuperação | Restaurar a partir de backups confiáveis, atualizar sistemas e monitorar reincidência. |
| Revisão | Documentar impacto, causas, melhorias e lições aprendidas. |

Em suspeita de coleta de credenciais, usar um equipamento confiável para revisar acessos, revogar sessões e redefinir senhas afetadas. O pagamento de resgate não garante recuperação ou que dados tenham sido apagados pelo autor do ataque.

## Limitações dos controles

- Antivírus não detecta todas as ameaças e firewall não substitui monitoramento do endpoint.
- Uma permissão de teclado ou gravação de arquivos não prova, isoladamente, comportamento malicioso.
- MFA não protege todos os dados digitados e não deve ser considerado suficiente por si só.
- Backups precisam estar disponíveis e íntegros, e a recuperação precisa ser testada.

## Fontes

- https://www.ic3.gov/CSA/2023/231019.pdf
- https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8374r1.pdf
- https://attack.mitre.org/techniques/T1486/
- https://attack.mitre.org/techniques/T1056/001/
