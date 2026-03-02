from abc import ABC, abstractmethod
import re

class ProducaoAviofyAPI(ABC):
    @abstractmethod
    def obter_status_pedido(self, id_pedido: str) -> str:
        pass

class ErpFabricaLegado:
    def buscar_status_no_banco_dbf(self, codigo_ordem: int) -> int:
        print(f"[LEGADO] Lendo DBF da ordem {codigo_ordem}...")
        return 2

class AviofyAdapter(ProducaoAviofyAPI):
    def __init__(self, erp_legado: ErpFabricaLegado):
        self.erp_legado = erp_legado

    def obter_status_pedido(self, id_pedido: str) -> str:
        numeros = re.sub(r'\D', '', id_pedido)
        codigo_numerico = int(numeros) if numeros else 0

        codigo_status = self.erp_legado.buscar_status_no_banco_dbf(codigo_numerico)
        
        status_map = {
            1: "AGUARDANDO_CORTE",
            2: "EM_COSTURA",
            3: "PRONTO_PARA_EXPEDICAO"
        }
        return status_map.get(codigo_status, "STATUS_DESCONHECIDO")

def atualizar_dashboard_aviofy(api: ProducaoAviofyAPI, id_pedido: str):
    status = api.obter_status_pedido(id_pedido)
    print(f"[AVIOFY DASHBOARD] O pedido {id_pedido} está atualmente: {status}")

if __name__ == "__main__":
    sistema_velho = ErpFabricaLegado()
    adapter = AviofyAdapter(sistema_velho)

    atualizar_dashboard_aviofy(adapter, "PED-2026-099")