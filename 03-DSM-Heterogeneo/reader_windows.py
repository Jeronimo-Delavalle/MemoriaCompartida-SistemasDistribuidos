import redis

r = redis.Redis(host="127.0.0.1", port=6379, decode_responses=True)

print("Leido desde Windows antes de modificar:")
print("mensaje_dsm:", r.get("mensaje_dsm"))
print("contador_dsm:", r.get("contador_dsm"))

r.set("mensaje_dsm", "Actualizado desde Windows")
nuevo_contador = r.incr("contador_dsm", -1)

print("\nActualizado desde Windows:")
print("mensaje_dsm:", r.get("mensaje_dsm"))
print("contador_dsm:", nuevo_contador)