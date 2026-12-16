# coding: utf-8
import ssl
import getpass
import logging
import re
from slixmpp import ClientXMPP


class MiBot(ClientXMPP):
    def __init__(self, jid, clave):
        super().__init__(jid, clave)
        self.add_event_handler("session_start", self.callback_para_session_start)
        self.add_event_handler("message", self.callback_para_message)
        self.add_event_handler("chatstate_active", self.cb_active)
        self.add_event_handler("chatstate_composing", self.cb_composing)
        self.add_event_handler("chatstate_paused", self.cb_paused)
        self.add_event_handler("chatstate_inactive", self.cb_inactive)
        self.add_event_handler("changed_status", self.cb_estado)

    async def callback_para_session_start(self, evento):
        self.send_presence()
        await self.get_roster()

    def callback_para_message(self, evento):
        print(f"Recibido un mensaje de tipo {evento['type']} desde {evento['from']}")
        print(f"Que dice: {evento['body']}")
        # Solo respondemos a los mensajes de tipo chat
        if evento["type"] == "chat":
            msg = self.Message()                      # Mensaje vacío
            msg["to"] = evento["from"]                # Al remitente
            msg["type"] = "chat"
            # "=a%b": indica si cada número es par o impar
            numeros = re.fullmatch(r"=\s*(\d+)\s*%\s*(\d+)\s*", evento["body"])
            if numeros:
                msg["body"] = self.paridad(int(numeros[1]), int(numeros[2]))
            elif evento["body"].startswith("="):
                # Calculadora: evalúa lo que va detrás del "=" (eval no es seguro, solo para prácticas)
                msg["body"] = str(eval(evento["body"][1:]))
            else:
                msg["body"] = "¿%s?" % evento["body"] # El mismo texto entre interrogantes
            msg["chat_state"] = "active"
            msg.send()

    def paridad(self, a, b):
        if a % 2 == 0 and b % 2 == 0:
            return "los dos números son pares"
        if a % 2 != 0 and b % 2 != 0:
            return "los dos números son impares"
        tipo_a = "par" if a % 2 == 0 else "impar"
        tipo_b = "par" if b % 2 == 0 else "impar"
        return f"{a} es {tipo_a} y {b} es {tipo_b}"

    def cb_estado(self, evento):
        # Solo nos interesan los cambios de estado del usuario test
        if evento["from"].bare != "test@ingserv123":
            return
        estados = {
            "available": "disponible",
            "chat": "hablador",
            "away": "ausente",
            "xa": "en ausencia extendida",
            "dnd": "en no molestar",
        }
        estado = estados.get(evento["type"])
        if estado is None:                            # Desconexión u otras stanzas
            return
        texto = f"Estás {estado}"
        if evento["status"]:                          # Mensaje de estado, si lo hay
            texto += f": {evento['status']}"
        msg = self.Message()
        msg["to"] = evento["from"]
        msg["type"] = "chat"
        msg["body"] = texto
        msg["chat_state"] = "active"
        msg.send()

    def cb_active(self, evento):
        print(f"{evento['from'].bare} está activo")

    def cb_composing(self, evento):
        print(f"{evento['from'].bare} está escribiendo...")

    def cb_paused(self, evento):
        print(f"{evento['from'].bare} ha parado de escribir")

    def cb_inactive(self, evento):
        print(f"{evento['from'].bare} está inactivo")


jid = "bot@ingserv123"
clave = getpass.getpass("Clave del bot: ")
ip = "localhost"
puerto = 5222

logging.basicConfig(level=logging.INFO, format='%(levelname)-8s %(message)s')

cliente = MiBot(jid, clave)
cliente.register_plugin("xep_0085")     # chatstates

ssl_context = ssl.create_default_context()
ssl_context.check_hostname = False
ssl_context.verify_mode = ssl.CERT_NONE
cliente.ssl_context = ssl_context

cliente.connect((ip, puerto))
cliente.process(forever=True)