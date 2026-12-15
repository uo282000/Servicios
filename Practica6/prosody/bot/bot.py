# coding: utf-8
import ssl
import getpass
import logging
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

    async def callback_para_session_start(self, evento):
        self.send_presence()
        await self.get_roster()

    def callback_para_message(self, evento):
        print(f"Recibido un mensaje de tipo {evento['type']} desde {evento['from']}")
        print(f"Que dice: {evento['body']}")
        # Solo respondemos a los mensajes de tipo chat
        if evento["type"] == "chat":
            cuerpo = evento["body"]
            if cuerpo.startswith("="):
                try:
                    respuesta = str(eval(cuerpo[1:]))   # evalúa la expresión
                except Exception:
                    respuesta = "Expresión no válida"
            else:
                respuesta = "¿%s?" % cuerpo
            msg = self.Message()                      # Mensaje vacío
            msg["to"] = evento["from"]                # Al remitente
            msg["type"] = "chat"
            msg["body"] = respuesta     # El mismo texto entre interrogantes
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