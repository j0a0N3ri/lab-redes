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

## Parte C

1.

A principal diferença é que, no unicast, o servidor precisa enviar a mesma mensagem individualmente para cada cliente, gerando três transmissões na rede. Já no multicast, o servidor envia apenas uma vez para o grupo multicast, e todos os clientes inscritos nesse grupo recebem a mensagem ao mesmo tempo. Isso reduz o tráfego na rede e torna a comunicação mais eficiente.

2.

O TTL (Time-To-Live) define até onde um pacote multicast pode circular na rede antes de ser descartado. Ele é importante para limitar o alcance da mensagem, evitando que ela seja propagada para redes onde não é necessária e reduzindo tráfego desnecessário.

3.

Se um cliente ficar offline e voltar depois, ele não recebe os avisos que foram enviados enquanto estava desconectado. O multicast não armazena mensagens para entregar posteriormente; apenas os clientes que estão inscritos no grupo no momento do envio recebem os pacotes.

No meu teste, o servidor enviou corretamente os cinco avisos e o cliente conseguiu entrar no grupo multicast, porém as mensagens não chegaram ao cliente. Também testei utilizando a interface de loopback, conforme sugerido no roteiro, mas o comportamento permaneceu o mesmo. Esse tipo de problema pode ocorrer devido a restrições da interface de rede ou do próprio ambiente de execução, como descrito na seção de solução de problemas do roteiro.

## Parte D

1.
O WebSocket começa utilizando uma requisição HTTP para realizar o handshake com o servidor. Após esse processo, a conexão é atualizada para o protocolo WebSocket e permanece aberta, permitindo a troca de mensagens em tempo real nos dois sentidos, sem a necessidade de criar uma nova conexão para cada mensagem.

2.
No WebSocket, o servidor conhece todos os clientes que estão conectados e envia as mensagens diretamente para eles através das conexões já abertas. No Multicast, a mensagem é enviada para um grupo multicast, e somente os clientes que fazem parte desse grupo recebem os pacotes. Ou seja, no WebSocket o servidor controla os clientes conectados, enquanto no Multicast a distribuição é feita pela própria rede.

3.
O WebSocket é mais adequado para um mural em tempo real porque mantém uma conexão contínua entre cliente e servidor, permitindo que qualquer mensagem seja enviada imediatamente para todos os clientes conectados. Embora tanto o TCP quanto o WebSocket utilizem conexões contínuas, o WebSocket já oferece um protocolo próprio para comunicação em tempo real, facilitando o desenvolvimento desse tipo de aplicação.