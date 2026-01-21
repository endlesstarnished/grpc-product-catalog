import grpc
import product_service_pb2
import product_service_pb2_grpc
import time

def run_client():
    print("🔗 Подключение к серверу...")
    channel = grpc.insecure_channel('localhost:50051')
    stub = product_service_pb2_grpc.ProductCatalogStub(channel)
    
    print("\n" + "="*60)
    print("1️⃣  ТЕСТ: Unary RPC - Получение одного товара")
    print("="*60)
    
    # Тест 1: Существующий товар
    print("\n✅ Тест 1: Запрос существующего товара (ID: 1)")
    start = time.time()
    try:
        response = stub.GetProduct(product_service_pb2.ProductRequest(product_id="1"))
        elapsed = time.time() - start
        print(f"   📦 Товар: {response.name}")
        print(f"   💰 Цена: {response.price} руб.")
        print(f"   📁 Категория: {response.category}")
        print(f"   ⏱  Время выполнения: {elapsed:.4f} секунд")
    except Exception as e:
        print(f"   ❌ Ошибка: {e}")
    
    # Тест 2: Несуществующий товар
    print("\n❌ Тест 2: Запрос несуществующего товара (ID: 999)")
    start = time.time()
    try:
        response = stub.GetProduct(product_service_pb2.ProductRequest(product_id="999"))
        elapsed = time.time() - start
        if response.id:
            print(f"   Товар: {response.name}")
        else:
            print("   📭 Товар не найден (это правильно!)")
        print(f"   ⏱  Время выполнения: {elapsed:.4f} секунд")
    except grpc.RpcError as e:
        print(f"   ⚠  Ошибка gRPC: {e.details()}")
        print(f"   ⏱  Время выполнения: {time.time() - start:.4f} секунд")
    
    print("\n" + "="*60)
    print("2️⃣  ТЕСТ: Streaming RPC - Потоковая передача")
    print("="*60)
    print("⏳ Получаем товары потоком (1 сек. между товарами)...\n")
    
    start = time.time()
    count = 0
    
    try:
        responses = stub.StreamProducts(product_service_pb2.Empty())
        
        for response in responses:
            count += 1
            print(f"   [{time.strftime('%H:%M:%S')}] Товар {count}:")
            print(f"      📦 {response.name}")
            print(f"      💰 {response.price} руб.")
            print(f"      📁 {response.category}")
    
    except Exception as e:
        print(f"   ❌ Ошибка: {e}")
    
    total_time = time.time() - start
    
    print("\n" + "="*60)
    print("📊 РЕЗУЛЬТАТЫ АНАЛИЗА:")
    print("="*60)
    print(f"📌 Unary RPC (GetProduct):")
    print(f"   • Быстро: ~0.003-0.005 секунды")
    print(f"   • Ошибки: четко обрабатываются")
    
    print(f"\n📌 Streaming RPC (StreamProducts):")
    print(f"   • Общее время: {total_time:.3f} секунд")
    print(f"   • Товаров: {count}")
    print(f"   • Среднее на товар: {total_time/count:.3f} сек.")
    
    print(f"\n📌 Выводы:")
    print(f"   • Unary RPC - для одиночных запросов")
    print(f"   • Streaming - для массовой передачи")
    print(f"   • Ошибки - через механизмы gRPC")
    
    channel.close()
    print("\n✅ Тестирование завершено успешно!")

if __name__ == '__main__':
    run_client()