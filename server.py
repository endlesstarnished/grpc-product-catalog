import grpc
from concurrent import futures
import time
import product_service_pb2
import product_service_pb2_grpc

class ProductCatalog(product_service_pb2_grpc.ProductCatalogServicer):
    def __init__(self):
        self.products = {
            "1": {"id": "1", "name": "iPhone 15", "price": 99990, "category": "Телефоны"},
            "2": {"id": "2", "name": "MacBook Air", "price": 129990, "category": "Ноутбуки"},
            "3": {"id": "3", "name": "AirPods Pro", "price": 24990, "category": "Наушники"}
        }
        print("✅ Сервер: Загружено 3 товара")
    
    def GetProduct(self, request, context):
        print(f"📥 Сервер: Запрос товара ID={request.product_id}")
        
        if request.product_id in self.products:
            product = self.products[request.product_id]
            return product_service_pb2.ProductResponse(
                id=product["id"],
                name=product["name"],
                price=product["price"],
                category=product["category"]
            )
        else:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details(f"Товар с ID {request.product_id} не найден")
            return product_service_pb2.ProductResponse()
    
    def StreamProducts(self, request, context):
        print("📡 Сервер: Начало потоковой передачи")
        
        for product_id in ["1", "2", "3"]:
            product = self.products[product_id]
            yield product_service_pb2.ProductResponse(
                id=product["id"],
                name=product["name"],
                price=product["price"],
                category=product["category"]
            )
            time.sleep(1)  # Пауза для наглядности
        
        print("✅ Сервер: Поток завершен")

def run_server():
    print("🚀 Запуск gRPC сервера...")
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    product_service_pb2_grpc.add_ProductCatalogServicer_to_server(ProductCatalog(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print("✅ Сервер запущен на localhost:50051")
    print("⏸  Нажмите Ctrl+C для остановки\n")
    
    try:
        while True:
            time.sleep(3600)
    except KeyboardInterrupt:
        print("\n🛑 Остановка сервера...")
        server.stop(0)

if __name__ == '__main__':
    run_server()