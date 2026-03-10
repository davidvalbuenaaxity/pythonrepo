import time
from contextlib import contextmanager


def batch_generator(data, size):

    for i in range(0, len(data), size):
        yield data[i : i + size]


@contextmanager
def timer():

    start = time.time()

    yield

    end = time.time()

    print("Tiempo:", round(end - start, 2), "segundos")


def retry(max_attempts=3):

    def decorator(func):

        def wrapper(*args, **kwargs):

            for attempt in range(max_attempts):

                try:
                    return func(*args, **kwargs)

                except Exception as e:

                    print(f"Intento {attempt+1} falló:", e)

                    time.sleep(attempt + 1)

            raise Exception("Todos los intentos fallaron")

        return wrapper

    return decorator


@retry(3)
def unstable_function():

    print("Ejecutando función")

    raise ValueError("Error simulado")


def main():

    data = [1, 2, 3, 4, 5, 6]

    print("Generador por lotes")

    for batch in batch_generator(data, 2):
        print(batch)

    print("\nProbando temporizador")

    with timer():
        time.sleep(2)

    print("\nProbando decorador")

    try:
        unstable_function()
    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
