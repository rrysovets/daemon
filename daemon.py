import asyncio
import threading


class SMPDemon:
    def __init__(self, source, protocol):
        self.source = source
        self.protocol = protocol

        self._thread = None
        self._stop_event = threading.Event()

        self._loop = asyncio.get_running_loop()
        self._waiters = {}
        self._lock = threading.Lock()

    def start(self):
        """запускает цикл опроса рс-порта в отдельном треде"""
        self._stop_event.clear()

        self._thread = threading.Thread(
            target=self._reader_loop,
            daemon=True,
        )
        self._thread.start()

    def stop(self):
        self._stop_event.set()
        self._thread.join()

    def send(self, data):
        #TODO В будующем отправка данных через транспорт 
        pass

    def wait_for_signature(self, code): #синхронная функция возвращает фьючер
        future = self._loop.create_future()

        with self._lock:
            if code in self._waiters:
                raise RuntimeError(
                    f"Already waiting for code {code}"
                )

            self._waiters[code] = future

        return future

    def _reader_loop(self):
        """сам цикл опроса итерируемого источника нужных нам пакетов, проверка условий"""
        for frame in self.source:
            if self._stop_event.is_set():
                break

            packet = self.protocol.parse(frame)#какая-то логика добычи данных из пакето
            self._dispatch(packet)

    def _dispatch(self, packet):
        """
        проверяет условия на наличие нужных данных в пакете
        если данные удовлетворяют удаляет фьючер из ожидания и 
        отдаёт в ивентлуп данные через колбэк(лямбду)
        """
        code = self.protocol.get_code(packet)

        with self._lock:
            if self._waiters[code] == packet.code:
                future = self._waiters.pop(code, None)

        if future is not None:
            self._loop.call_soon_threadsafe(
                lambda: future.set_result(packet),
                future,
                packet,
            )


    
    


async def test_profile_read(demon):
    future = demon.wait_for_signature(code=1)
    packet = await asyncio.wait_for(future, timeout=5)
    assert packet is not None


async def test_device_status(demon):
    future = demon.wait_for_signature(code=2)
    packet = await asyncio.wait_for(future, timeout=5)
    assert packet is not None

