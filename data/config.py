from environs import Env

env = Env()
env.read_env()

BOT_TOKEN = env.str("BOT_TOKEN")
ADMINS = env.list("ADMINS")
ip = env.str("ip")

# Database config
DB_HOST = env.str("ip")
DB_NAME = env.str("DBNAME")
DB_USER = env.str("DBUSER", "postgres")  # Default: postgres
DB_PASSWORD = env.str("PASSWORD")
DB_PORT = env.int("DBPORT", 5432)  # Default: 5432
