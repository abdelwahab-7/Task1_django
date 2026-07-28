
## How to run with Docker

1. Build the image:
   `docker build -t todo-api .`
2. Run the container (this names it 'todo-app'):
   `docker run --name todo-app -p 8000:8000 todo-api`

## Database Setup
Since the SQLite database is excluded from version control, you will need to run migrations and create a user inside the container. Open a second terminal and run:

1. `docker exec -it todo-app python manage.py makemigrations`
2. `docker exec -it todo-app python manage.py migrate`
3. `docker exec -it todo-app python manage.py createsuperuser`
