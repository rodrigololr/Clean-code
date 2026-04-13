"""
Exemplo: processamento concorrente com fila thread-safe.
"""

from queue import Empty, Queue
from threading import Lock, Thread


def _worker(tasks: Queue[int], results: list[int], lock: Lock) -> None:
    """Consome tarefas da fila e armazena resultados com sincronização mínima."""
    while True:
        try:
            value = tasks.get_nowait()
        except Empty:
            return

        transformed = value * value
        with lock:
            results.append(transformed)
        tasks.task_done()


def square_in_parallel(values: list[int], workers: int = 2) -> list[int]:
    """Processa valores em paralelo e retorna resultado ordenado."""
    task_queue: Queue[int] = Queue()
    for value in values:
        task_queue.put(value)

    results: list[int] = []
    lock = Lock()

    threads = [
        Thread(target=_worker, args=(task_queue, results, lock), daemon=True)
        for _ in range(max(1, workers))
    ]

    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    return sorted(results)


if __name__ == "__main__":
    print(square_in_parallel([1, 2, 3, 4, 5], workers=3))
