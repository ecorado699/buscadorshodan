import shodan
from collections import defaultdict

# Coloca aquí tu API Key de Shodan
SHODAN_API_KEY = "TFlRaycXdIrtpqttZRPJPNFYMPofV7G6"

def main():
    try:
        # Inicializar cliente
        api = shodan.Shodan(SHODAN_API_KEY)

        # Filtro: búsqueda en Guatemala (puedes cambiar city:"Guatemala" si quieres algo más específico)
        query = 'city:jutiapa contry:"gt"'

        print(f"Ejecutando búsqueda en Shodan con query: {query}\n")
        results = api.search(query)

        # Almacenar IPs y puertos
        ips = set()
        puertos = defaultdict(set)  # clave: puerto, valor: conjunto de IPs

        # Mostrar resultados en consola
        for result in results['matches']:
            ip = result['ip_str']
            port = result.get('port', 'Desconocido')
            org = result.get('org', 'N/A')
            data = result.get('data', '').strip()

            print("="*60)
            print(f"IP: {ip}")
            print(f"Puerto: {port}")
            print(f"Organización: {org}")
            print(f"Banner:\n{data[:200]}...")  # solo muestra un pedazo para no saturar

            # Acumular para resumen
            ips.add(ip)
            puertos[port].add(ip)

        # Resumen final
        print("Emmanuel Alejandro Corado Mansilla")
        print("Emmanuel Alejandro Corado Mansilla")
        print("\n" + "="*60)
        print(" RESUMEN DE RESULTADOS")
        print(f"Total de direcciones IP únicas: {len(ips)}")
        print("Total de IPs por puerto abierto:")
        for port, ip_set in puertos.items():
            print(f" - Puerto {port}: {len(ip_set)} IPs")

    except shodan.APIError as e:
        print(f"Error en la API de Shodan: {e}")

if __name__ == "__main__":
    main()
