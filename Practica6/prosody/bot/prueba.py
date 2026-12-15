import ssl, getpass, logging
from slixmpp import ClientXMPP

class Prueba(ClientXMPP):
    def __init__(self, jid, clave):
        super().__init__(jid, clave)
        self.add_event_handler("session_start", self.inicio)

    async def inicio(self, evento):
        self.send_presence()
        await self.get_roster()
        self.send_message(mto="bot@ingserv123", mbody="hola bot", mtype="chat")
        self.disconnect()

jid = "uo282000@ingserv123"
cliente = Prueba(jid, getpass.getpass("Clave: "))
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
cliente.ssl_context = ctx
cliente.connect(("localhost", 5222))
cliente.process(forever=False)