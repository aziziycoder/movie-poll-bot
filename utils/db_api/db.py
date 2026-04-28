import psycopg2
from psycopg2 import sql
from data.config import DB_HOST, DB_NAME, DB_USER, DB_PASSWORD, DB_PORT

class Database:
    def __init__(self):
        self.connection = None
        
    def connect(self):
        """Bazaga ulanish"""
        try:
            self.connection = psycopg2.connect(
                host=DB_HOST,
                database=DB_NAME,
                user=DB_USER,
                password=DB_PASSWORD,
                port=DB_PORT
            )
            self.create_tables()
        except Exception as e:
            print(f"Database connection error: {e}")
    
    def create_tables(self):
        """Jadvallarni yaratish"""
        if not self.connection:
            return
            
        cursor = self.connection.cursor()
        try:
            # Users survey jadvalini yaratish
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS user_surveys (
                    id SERIAL PRIMARY KEY,
                    user_id BIGINT UNIQUE NOT NULL,
                    full_name VARCHAR(255),
                    phone_number VARCHAR(20),
                    age INTEGER,
                    grade VARCHAR(50),
                    school VARCHAR(255),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            self.connection.commit()
        except Exception as e:
            print(f"Create tables error: {e}")
            self.connection.rollback()
        finally:
            cursor.close()
    
    def add_user_survey(self, user_id, full_name, phone_number, age, grade, school):
        """Foydalanuvchi so'rovnomasini bazaga qo'shish"""
        if not self.connection:
            return False
            
        cursor = self.connection.cursor()
        try:
            cursor.execute("""
                INSERT INTO user_surveys (user_id, full_name, phone_number, age, grade, school)
                VALUES (%s, %s, %s, %s, %s, %s)
                ON CONFLICT (user_id) DO UPDATE SET
                    full_name = EXCLUDED.full_name,
                    phone_number = EXCLUDED.phone_number,
                    age = EXCLUDED.age,
                    grade = EXCLUDED.grade,
                    school = EXCLUDED.school,
                    updated_at = CURRENT_TIMESTAMP
            """, (user_id, full_name, phone_number, age, grade, school))
            self.connection.commit()
            return True
        except Exception as e:
            print(f"Add user survey error: {e}")
            self.connection.rollback()
            return False
        finally:
            cursor.close()
    
    def get_user_survey(self, user_id):
        """Foydalanuvchi so'rovnomasini olish"""
        if not self.connection:
            return None
            
        cursor = self.connection.cursor()
        try:
            cursor.execute("""
                SELECT user_id, full_name, phone_number, age, grade, school
                FROM user_surveys
                WHERE user_id = %s
            """, (user_id,))
            result = cursor.fetchone()
            return result
        except Exception as e:
            print(f"Get user survey error: {e}")
            return None
        finally:
            cursor.close()
    
    def close(self):
        """Bazani yopish"""
        if self.connection:
            self.connection.close()


# Global database instance
db = Database()
