import redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)
r.set("mensaje_dsm", "Escrito desde Linux (WSL2)")
r.incr("contador_dsm", 100)
#r.set("contador_dsm", 10)

print("Escrito desde Linux:")
print("mensaje_dsm:", r.get("mensaje_dsm"))
print("contador_dsm:", r.get("contador_dsm"))