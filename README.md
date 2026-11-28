Museu de Dinossauros (Django)

Projeto web desenvolvido em Python e Django para o catálogo de espécies de um Museu de Dinossauros, com cadastro, visualização de detalhes, registro de visitas, contador de entradas por sessão, validações de formulário e interações no navegador com JavaScript.

Funcionalidades do projeto

- Listagem do acervo (`/`): exibe os dinossauros cadastrados em cartões com período, tamanho em metros e contagem de visitas.
- Página de detalhes (`/dinossauro/<id>/` ou rota configurada em `museu/urls.py`): mostra os dados completos da espécie, permite alternar informações extras/curiosidades no navegador e comparar tamanhos em um quiz/interação em JavaScript.
- Registro de visitas e sessão: atualiza a contagem de visitas e acompanha as entradas do visitante na sessão (`request.session`).
- Cadastro com validação (`/novo/`): formulário com `ModelForm` e validações (como tamanho maior que zero e regras de preenchimento), exibindo mensagens de erro quando algo precisa ser corrigido.
- *Painel administrativo (`/admin/`): gerenciamento dos registros pelo superusuário do Django.

Tecnologias utilizadas

- Python 3.10+
- Django
- HTML5, CSS3 e JavaScript
- SQLite (banco de dados local padrão do Django)

Como rodar o projeto localmente

Abra o terminal na pasta raiz do projeto (`museu_dino`) e execute:

```powershell

1. Ative o ambiente virtual (se já estiver criado na pasta pai ou na raiz)
.\venv\Scripts\activate
Caso o venv esteja uma pasta acima:
..\venv\Scripts\activate

2. Instale o Django (caso ainda não esteja instalado no ambiente)
pip install django

3. Aplique as migrações do banco de dados
python manage.py makemigrations museu
python manage.py migrate

4. Crie um superusuário (opcional, para acessar /admin/)
python manage.py createsuperuser

5. Inicie o servidor de desenvolvimento
python manage.py runserver
