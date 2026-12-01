# chamados-ads
API de Chamados de Suporte (chamados-ads)

Estudante: Maria Alexsandra Tomaz

Objetivo do Projeto

Desenvolver uma API REST para o gerenciamento de chamados de suporte de uma equipe de TI, permitindo registrar solicitações e acompanhar o atendimento de ponta a ponta.

Ao longo do desenvolvimento do projeto, a aplicação contemplará as seguintes funcionalidades:

Cadastrar, consultar, atualizar e excluir registros de chamados;

Persistir os dados em banco SQLite;

Validar dados de entrada e retornar mensagens de erro adequadas;

Buscar, filtrar e paginar resultados;

Executar testes automatizados e documentar o uso da API.

 Instalação das Dependências

Este projeto utiliza o gerenciador de pacotes e ambientes uv. Para instalar as dependências exatamente nas versões definidas no arquivo uv.lock, execute o comando abaixo no terminal:

uv sync --locked


 Como Executar a Aplicação

Para iniciar o servidor Flask no ambiente do GitHub Codespaces, execute:

uv run flask --app app run --host=0.0.0.0 --port=5000


(Caso queira rodar localmente em sua máquina, você também pode utilizar uv run flask run.)

 Acessando a Rota Inicial e Resposta Esperada

Com o servidor em execução:

Acesse a URL disponibilizada pelo Codespaces na aba Portas (porta 5000) ou abra no navegador/cliente HTTP (como curl, Postman ou Insomnia) o endereço:

http://localhost:5000/


Faça uma requisição GET / para a rota inicial.

Resposta Esperada

A API retornará o status HTTP 200 OK com o seguinte corpo em formato JSON:

{
  "mensagem": "API funcionando"
}
