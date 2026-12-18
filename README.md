##  RESPOSTAS DA PROVA 

Questão 01 -Validadores.
 Os validadores definidos em projetos/validators.py são funções que verificam a validade dos dados antes de serem salvos no banco de dados, mas eles não alteram a estrutura do banco de dados em si. Ademais, não altera porque validam os dados antes de serem salvos e não modificam a estrutura do banco. 

Questão 02 - Formulários 
 Ataques de Cross-Site-Request-Forgery; O usuário recebe um erro 403.

Questão 03 - Upload do Banner
 A ProjetoDeleteView no Django é projetada para seguir o padrão de segurança. A exclusão de um objeto é uma ação destrutiva; caso permita que a ação aconteça apenas com uma requisição GET poderia levar a exclusões acidentais.

Questão 04 - CBVs
 Esconder os botões no template não impede que usuários mal-intencionados acessem as URLs de edição e exclusão diretamente. O cookie sessionid guarda um identificador único da sessão do usuário, permitindo que o servidor associe requisições subsequentes ao mesmo usuário. Os dados da sessão ficam armazenados no banco de dados ou em cache no servidor, dependendo da configuração do Django.

Questão 05 - Autenticação e Autorização
 A lista de projetos vistos pode ser guardada tanto na sessão do usuário quanto diretamente em um cookie. Para guardar na sessão, você pode usar o objeto request.session, que é um dicionário que persiste entre requisições. Já quando é guardado em cookie o usuário acessa a página de detalhes do projeto, a view é chamada e renderiza o template --- no template é adicionado um script de JS que lê o cookie e adiciona ele na lista de projetos vistos. Ademais, o cookie é atualizado com a lista de projetos vistos. 

