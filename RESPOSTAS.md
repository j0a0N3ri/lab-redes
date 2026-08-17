# RESPOSTAS

Parte A

1.
Se o cliente for iniciado antes do servidor, ocorrerá um erro de conexão, pois não haverá nenhum servidor aguardando conexões na porta utilizada. Isso acontece porque o TCP é um protocolo orientado à conexão: primeiro o servidor precisa estar ativo e esperando um cliente se conectar. Somente depois o cliente consegue estabelecer a conexão e iniciar a troca de mensagens.

2.
O TCP garante que as mensagens cheguem na ordem correta porque utiliza um mecanismo de confirmação de recebimento (ACKs) e controle da sequência das mensagens. Dessa forma, o protocolo consegue verificar se os dados chegaram corretamente e manter a ordem em que foram enviados, retransmitindo informações quando necessário.

3.
Na implementação atual, o código não suporta dois clientes conectados ao mesmo tempo. Isso acontece porque o servidor aceita apenas uma conexão através de um único Socket e permanece se comunicando com esse cliente até o encerramento da conexão. Para atender vários clientes simultaneamente, seria necessário criar uma nova thread para cada conexão aceita ou utilizar algum mecanismo de concorrência.