import java.io.*;
import java.net.*;
import java.util.Scanner;

public class ClienteTCP {

    public static void main(String[] args) throws IOException {

        Socket socket = new Socket("localhost", 5002);

        BufferedReader entrada = new BufferedReader(
                new InputStreamReader(socket.getInputStream()));

        PrintWriter saida = new PrintWriter(
                socket.getOutputStream(), true);

        Scanner scanner = new Scanner(System.in);

        System.out.println("Conectado ao servidor!");

        while (true) {

            System.out.print("Digite uma mensagem: ");
            String mensagem = scanner.nextLine();

            saida.println(mensagem);

            String resposta = entrada.readLine();

            System.out.println("Servidor: " + resposta);

            if (mensagem.equalsIgnoreCase("sair")) {
                break;
            }
        }

        socket.close();
        scanner.close();
    }
}