import json
from kafka import KafkaConsumer
import psycopg2
import time

time.sleep(20)

consumer = KafkaConsumer(
    'dbserver1.public.products',
    bootstrap_servers='kafka:29092',
    value_deserializer=lambda x: json.loads(x.decode('utf-8')) if x else None,
    auto_offset_reset='earliest'
)

conn = psycopg2.connect(
    dbname="target_db",
    user="postgres",
    password="postgres",
    host="target-db"
)

cursor = conn.cursor()

for message in consumer:
    if message.value is None:
        continue

    payload = message.value.get('payload')
    if payload is None:
        continue

    op = payload.get('op')

    if op in ['c', 'u']:
        data = payload['after']
        id = data['id']
        name = data['name']
        price = data['price_cents'] / 100
        created = data['created_at']

        cursor.execute("""
        INSERT INTO products_replicated (id, name, price_dollars, source_created_at)
        VALUES (%s, %s, %s, %s)
        ON CONFLICT (id)
        DO UPDATE SET name=%s, price_dollars=%s;
        """, (id, name, price, created, name, price))

    elif op == 'd':
        id = payload['before']['id']
        cursor.execute("DELETE FROM products_replicated WHERE id=%s", (id,))

    conn.commit()