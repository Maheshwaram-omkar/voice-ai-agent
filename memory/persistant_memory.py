try:
    import psycopg2
except ModuleNotFoundError:
    psycopg2 = None
from backend.config import settings


class PersistentMemory:

    def __init__(self):
        self.conn = None
        self.cursor = None
        self._connect()
        self.create_table()

    def _connect(self):
        if psycopg2 is None:
            print("PersistentMemory unavailable: psycopg2 is not installed.")
            self.conn = None
            self.cursor = None
            return

        try:
            self.conn = psycopg2.connect(
                dbname=settings.POSTGRES_DB,
                user=settings.POSTGRES_USER,
                password=settings.POSTGRES_PASSWORD,
                host=settings.POSTGRES_HOST,
                port=settings.POSTGRES_PORT
            )
            self.cursor = self.conn.cursor()
        except Exception as e:
            print(f"PersistentMemory DB connection failed: {e}")
            self.conn = None
            self.cursor = None

    # ----------------------------------
    # Create patient memory table
    # ----------------------------------

    def create_table(self):
        if not self.cursor:
            return

        query = """
        CREATE TABLE IF NOT EXISTS patient_memory (
            patient_id VARCHAR(50) PRIMARY KEY,
            preferred_language VARCHAR(20),
            preferred_doctor VARCHAR(100),
            last_appointment TEXT
        )
        """

        self.cursor.execute(query)
        self.conn.commit()

    # ----------------------------------
    # Save patient memory
    # ----------------------------------

    def save_memory(
        self,
        patient_id,
        preferred_language=None,
        preferred_doctor=None,
        last_appointment=None
    ):
        if not self.cursor:
            self._connect()
            if not self.cursor:
                return False

        query = """
        INSERT INTO patient_memory 
        (patient_id, preferred_language, preferred_doctor, last_appointment)

        VALUES (%s,%s,%s,%s)

        ON CONFLICT (patient_id)

        DO UPDATE SET
        preferred_language = EXCLUDED.preferred_language,
        preferred_doctor = EXCLUDED.preferred_doctor,
        last_appointment = EXCLUDED.last_appointment
        """

        self.cursor.execute(
            query,
            (
                patient_id,
                preferred_language,
                preferred_doctor,
                last_appointment
            )
        )

        self.conn.commit()
        return True

    # ----------------------------------
    # Retrieve patient memory
    # ----------------------------------

    def get_memory(self, patient_id):
        if not self.cursor:
            self._connect()
            if not self.cursor:
                return None

        query = """
        SELECT preferred_language, preferred_doctor, last_appointment
        FROM patient_memory
        WHERE patient_id = %s
        """

        self.cursor.execute(query, (patient_id,))
        result = self.cursor.fetchone()

        if not result:
            return None

        return {
            "preferred_language": result[0],
            "preferred_doctor": result[1],
            "last_appointment": result[2]
        }

    def close(self):
        if self.cursor:
            self.cursor.close()
            self.cursor = None
        if self.conn:
            self.conn.close()
            self.conn = None


# Global instance
persistent_memory = PersistentMemory()
