import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

class SupabaseService:
    def __init__(self):
        url: str = os.environ.get("SUPABASE_URL", "")
        key: str = os.environ.get("SUPABASE_KEY", "")
        if not url or not key:
            raise ValueError("SUPABASE_URL and SUPABASE_KEY must be set in environment variables")
        self.client: Client = create_client(url, key)

    def insert_number(self, value: int):
        status = "danger" if value >= 55 else "normal"
        data = {
            "value": value,
            "status": status
        }
        response = self.client.table("number_logs").insert(data).execute()
        return response.data

    def get_numbers(self, limit: int = 20):
        response = self.client.table("number_logs") \
            .select("*") \
            .order("created_at", desc=True) \
            .limit(limit) \
            .execute()
        return response.data

    def get_latest(self):
        response = self.client.table("number_logs") \
            .select("*") \
            .order("created_at", desc=True) \
            .limit(1) \
            .execute()
        return response.data[0] if response.data else None

supabase_service = SupabaseService()
