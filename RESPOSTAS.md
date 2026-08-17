# RESPOSTAS

Parte A

1.
Se o cliente for iniciado antes do servidor, ocorrerá um erro de conexão, pois não haverá nenhum servidor aguardando conexões na porta utilizada. Isso acontece porque o TCP é um protocolo orientado à conexão: primeiro o servidor precisa estar ativo e esperando um cliente se conectar. Somente depois o cliente consegue estabelecer a conexão e iniciar a troca de mensagens.

2.
O TCP garante que as mensagens cheguem na ordem correta porque utiliza um mecanismo de confirmação de recebimento (ACKs) e controle da sequência das mensagens. Dessa forma, o protocolo consegue verificar se os dados chegaram corretamente e manter a ordem em que foram enviados, retransmitindo informações quando necessário.

3.
Na implementação atual, o código não suporta dois clientes conectados ao mesmo tempo. Isso acontece porque o servidor aceita apenas uma conexão através de um único Socket e permanece se comunicando com esse cliente até o encerramento da conexão. Para atender vários clientes simultaneamente, seria necessário criar uma nova thread para cada conexão aceita ou utilizar algum mecanismo de concorrência.

## Parte B

1.
Com o servidor desligado, o cliente conseguiu enviar a mensagem, mas não recebeu nenhuma resposta e ficou aguardando. Isso acontece porque o UDP não estabelece uma conexão antes de enviar os dados e também não garante que o pacote será entregue. No TCP seria diferente, pois o cliente tentaria estabelecer uma conexão com o servidor e receberia um erro caso ele estivesse desligado.

2.
Dois exemplos de aplicações que utilizam UDP são plataformas de streaming, como a Twitch, e jogos online. Nesses casos, a velocidade é mais importante do que a confiabilidade. Se um pacote for perdido durante uma transmissão ao vivo ou em um jogo, normalmente é melhor continuar recebendo os próximos dados do que esperar a retransmissão, o que causaria atrasos e aumentaria a latência.

3.
A principal vantagem do UDP em relação ao TCP é a velocidade, pois ele não precisa estabelecer uma conexão antes de enviar os dados e possui menos controle sobre a transmissão. Já a principal desvantagem é que ele não garante a entrega nem a ordem dos pacotes. Se algum pacote for perdido, ele não é retransmitido, permitindo que a comunicação continue normalmente. Isso é ideal para aplicações em tempo real, como transmissões ao vivo e jogos online, onde a velocidade é mais importante do que a confiabilidade.