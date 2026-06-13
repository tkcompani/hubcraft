import uuid
from django.utils import timezone

def generate_order_id():
    date = timezone.now().strftime('%Y%m%d')
    return f"H-ORD-{date}-{uuid.uuid4().hex[:5].upper()}"

