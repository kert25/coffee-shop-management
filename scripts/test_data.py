import sys
import os
import random
from datetime import datetime, timedelta

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.database import SessionLocal
from models.models import MenuItem, Inventory, Recipe, Order, OrderItem
from sqlalchemy.sql import text

def seed_database():
    db = SessionLocal()
    
    try:
        # Очищаем таблицы в правильном порядке (с учетом foreign keys)
        db.execute(text("DELETE FROM order_items"))
        db.execute(text("DELETE FROM orders"))
        db.execute(text("DELETE FROM recipes"))
        db.execute(text("DELETE FROM menu_items"))
        db.execute(text("DELETE FROM inventory"))
        
        db.commit()
        print("Старые данные удалены")
        
        # ============== 1. СОЗДАЕМ МЕНЮ (20 позиций) ==============
        menu_items = [
            # Кофе
            MenuItem(name="Эспрессо", category="Кофе", price=120.00, available=True, description="Классический итальянский кофе 30 мл"),
            MenuItem(name="Капучино", category="Кофе", price=180.00, available=True, description="Эспрессо с молочной пеной 200 мл"),
            MenuItem(name="Латте", category="Кофе", price=200.00, available=True, description="Эспрессо с большим количеством молока 300 мл"),
            MenuItem(name="Американо", category="Кофе", price=150.00, available=True, description="Эспрессо с горячей водой 200 мл"),
            MenuItem(name="Раф", category="Кофе", price=220.00, available=True, description="Кофе со сливками и ванильным сиропом 300 мл"),
            
            # Чай
            MenuItem(name="Чай черный", category="Чай", price=100.00, available=True, description="Черный чай с бергамотом 400 мл"),
            MenuItem(name="Чай зеленый", category="Чай", price=100.00, available=True, description="Зеленый чай с жасмином 400 мл"),
            MenuItem(name="Чай фруктовый", category="Чай", price=130.00, available=True, description="Фруктовый чай с ягодами 400 мл"),
            MenuItem(name="Чай травяной", category="Чай", price=120.00, available=True, description="Травяной чай с мятой и мелиссой 400 мл"),
            
            # Выпечка
            MenuItem(name="Круассан", category="Выпечка", price=150.00, available=True, description="Французский круассан с маслом"),
            MenuItem(name="Маффин черничный", category="Выпечка", price=180.00, available=True, description="Маффин с черникой"),
            MenuItem(name="Круассан с шоколадом", category="Выпечка", price=170.00, available=True, description="Круассан с начинкой из шоколада"),
            MenuItem(name="Печенье овсяное", category="Выпечка", price=120.00, available=True, description="Домашнее овсяное печенье"),
            MenuItem(name="Багет с лососем", category="Выпечка", price=350.00, available=True, description="Багет с лососем и сливочным сыром"),
            
            # Десерты
            MenuItem(name="Тирамису", category="Десерты", price=280.00, available=True, description="Классический итальянский десерт с маскарпоне"),
            MenuItem(name="Чизкейк", category="Десерты", price=250.00, available=True, description="Нью-Йорк чизкейк с ягодным соусом"),
            MenuItem(name="Пanna cotta", category="Десерты", price=230.00, available=True, description="Итальянский десерт со сливками"),
            
            # Холодные напитки
            MenuItem(name="Фраппе", category="Холодные напитки", price=250.00, available=True, description="Холодный кофейный напиток со льдом 350 мл"),
            MenuItem(name="Айс-латте", category="Холодные напитки", price=230.00, available=True, description="Холодный латте со льдом 350 мл"),
            MenuItem(name="Лимонад", category="Холодные напитки", price=180.00, available=True, description="Домашний лимонад с мятой 400 мл"),
        ]
        
        for item in menu_items:
            db.add(item)
        
        db.commit()
        print("Меню добавлено (20 позиций)")
        
        # ============== 2. СОЗДАЕМ СКЛАД (25 позиций) ==============
        inventory_items = [
            # Кофе и чай
            Inventory(name="Кофе зерновой арабика", category="Кофе и чай", unit="кг", current_stock=15.0, min_stock=5.0, supplier="Кофейная компания"),
            Inventory(name="Кофе зерновой робуста", category="Кофе и чай", unit="кг", current_stock=10.0, min_stock=3.0, supplier="Кофейная компания"),
            Inventory(name="Чай черный листовой", category="Кофе и чай", unit="кг", current_stock=5.0, min_stock=2.0, supplier="Чайная компания"),
            Inventory(name="Чай зеленый листовой", category="Кофе и чай", unit="кг", current_stock=4.0, min_stock=1.5, supplier="Чайная компания"),
            Inventory(name="Чай фруктовый", category="Кофе и чай", unit="кг", current_stock=3.0, min_stock=1.0, supplier="Чайная компания"),
            Inventory(name="Чай травяной", category="Кофе и чай", unit="кг", current_stock=2.5, min_stock=1.0, supplier="Травы свежие"),
            
            # Молочные продукты
            Inventory(name="Молоко 3.2%", category="Молочные продукты", unit="л", current_stock=50.0, min_stock=20.0, supplier="Молочный комбинат"),
            Inventory(name="Сливки 10%", category="Молочные продукты", unit="л", current_stock=20.0, min_stock=8.0, supplier="Молочный комбинат"),
            Inventory(name="Сливки 33%", category="Молочные продукты", unit="л", current_stock=15.0, min_stock=5.0, supplier="Молочный комбинат"),
            Inventory(name="Масло сливочное", category="Молочные продукты", unit="кг", current_stock=8.0, min_stock=3.0, supplier="Молочный комбинат"),
            Inventory(name="Сыр сливочный", category="Молочные продукты", unit="кг", current_stock=5.0, min_stock=2.0, supplier="Сыроварня"),
            
            # Сиропы и добавки
            Inventory(name="Сироп ванильный", category="Сиропы и добавки", unit="л", current_stock=5.0, min_stock=2.0, supplier="Сиропы-М"),
            Inventory(name="Сироп карамельный", category="Сиропы и добавки", unit="л", current_stock=4.0, min_stock=1.5, supplier="Сиропы-М"),
            Inventory(name="Сироп лесной орех", category="Сиропы и добавки", unit="л", current_stock=3.0, min_stock=1.0, supplier="Сиропы-М"),
            Inventory(name="Сахар", category="Сиропы и добавки", unit="кг", current_stock=25.0, min_stock=10.0, supplier="Продуктовая база"),
            Inventory(name="Корица молотая", category="Сиропы и добавки", unit="г", current_stock=500, min_stock=100, supplier="Специи-М"),
            Inventory(name="Шоколадная крошка", category="Сиропы и добавки", unit="кг", current_stock=3.0, min_stock=1.0, supplier="Кондитерская"),
            
            # Выпечка
            Inventory(name="Мука пшеничная", category="Выпечка", unit="кг", current_stock=30.0, min_stock=10.0, supplier="Мукомольный завод"),
            Inventory(name="Яйца куриные", category="Выпечка", unit="шт", current_stock=300, min_stock=100, supplier="Птицефабрика"),
            Inventory(name="Черника замороженная", category="Выпечка", unit="кг", current_stock=5.0, min_stock=2.0, supplier="Ягодный мир"),
            Inventory(name="Шоколад темный", category="Выпечка", unit="кг", current_stock=4.0, min_stock=1.5, supplier="Кондитерская"),
            Inventory(name="Лосось слабосоленый", category="Выпечка", unit="кг", current_stock=3.0, min_stock=1.0, supplier="Рыбный цех"),
            
            # Посуда и расходники
            Inventory(name="Стаканы бумажные 200 мл", category="Посуда и расходники", unit="шт", current_stock=500, min_stock=200, supplier="Упаковка-М"),
            Inventory(name="Стаканы бумажные 300 мл", category="Посуда и расходники", unit="шт", current_stock=400, min_stock=150, supplier="Упаковка-М"),
            Inventory(name="Крышки для стаканов", category="Посуда и расходники", unit="шт", current_stock=1000, min_stock=300, supplier="Упаковка-М"),
            Inventory(name="Салфетки", category="Посуда и расходники", unit="шт", current_stock=2000, min_stock=500, supplier="Упаковка-М"),
            
            # Прочее
            Inventory(name="Лимоны", category="Прочее", unit="кг", current_stock=10.0, min_stock=3.0, supplier="Фруктовый рынок"),
            Inventory(name="Мята свежая", category="Прочее", unit="г", current_stock=300, min_stock=100, supplier="Травы свежие"),
        ]
        
        for item in inventory_items:
            db.add(item)
        
        db.commit()
        print("Склад заполнен (28 позиций)")
        
        # ============== 3. СОЗДАЕМ РЕЦЕПТЫ ==============
        # Получаем ID созданных записей для создания рецептов
        menu_items_in_db = db.query(MenuItem).all()
        inventory_items_in_db = db.query(Inventory).all()
        
        # Создаем словари для быстрого поиска по имени
        menu_dict = {item.name: item.id for item in menu_items_in_db}
        inventory_dict = {item.name: item.id for item in inventory_items_in_db}
        
        # Добавляем рецепты для каждого напитка/блюда
        recipes = [
            # Эспрессо
            Recipe(menu_item_id=menu_dict["Эспрессо"], inventory_id=inventory_dict["Кофе зерновой арабика"], quantity_required=0.018),
            
            # Капучино
            Recipe(menu_item_id=menu_dict["Капучино"], inventory_id=inventory_dict["Кофе зерновой арабика"], quantity_required=0.018),
            Recipe(menu_item_id=menu_dict["Капучино"], inventory_id=inventory_dict["Молоко 3.2%"], quantity_required=0.15),
            
            # Латте
            Recipe(menu_item_id=menu_dict["Латте"], inventory_id=inventory_dict["Кофе зерновой арабика"], quantity_required=0.018),
            Recipe(menu_item_id=menu_dict["Латте"], inventory_id=inventory_dict["Молоко 3.2%"], quantity_required=0.25),
            
            # Американо
            Recipe(menu_item_id=menu_dict["Американо"], inventory_id=inventory_dict["Кофе зерновой арабика"], quantity_required=0.018),
            
            # Раф
            Recipe(menu_item_id=menu_dict["Раф"], inventory_id=inventory_dict["Кофе зерновой арабика"], quantity_required=0.018),
            Recipe(menu_item_id=menu_dict["Раф"], inventory_id=inventory_dict["Сливки 10%"], quantity_required=0.05),
            Recipe(menu_item_id=menu_dict["Раф"], inventory_id=inventory_dict["Сироп ванильный"], quantity_required=0.02),
            
            # Чай черный
            Recipe(menu_item_id=menu_dict["Чай черный"], inventory_id=inventory_dict["Чай черный листовой"], quantity_required=0.005),
            
            # Чай зеленый
            Recipe(menu_item_id=menu_dict["Чай зеленый"], inventory_id=inventory_dict["Чай зеленый листовой"], quantity_required=0.005),
            
            # Чай фруктовый
            Recipe(menu_item_id=menu_dict["Чай фруктовый"], inventory_id=inventory_dict["Чай фруктовый"], quantity_required=0.008),
            
            # Чай травяной
            Recipe(menu_item_id=menu_dict["Чай травяной"], inventory_id=inventory_dict["Чай травяной"], quantity_required=0.008),
            
            # Круассан
            Recipe(menu_item_id=menu_dict["Круассан"], inventory_id=inventory_dict["Мука пшеничная"], quantity_required=0.08),
            Recipe(menu_item_id=menu_dict["Круассан"], inventory_id=inventory_dict["Масло сливочное"], quantity_required=0.04),
            Recipe(menu_item_id=menu_dict["Круассан"], inventory_id=inventory_dict["Яйца куриные"], quantity_required=1),
            
            # Маффин черничный
            Recipe(menu_item_id=menu_dict["Маффин черничный"], inventory_id=inventory_dict["Мука пшеничная"], quantity_required=0.06),
            Recipe(menu_item_id=menu_dict["Маффин черничный"], inventory_id=inventory_dict["Черника замороженная"], quantity_required=0.03),
            Recipe(menu_item_id=menu_dict["Маффин черничный"], inventory_id=inventory_dict["Яйца куриные"], quantity_required=1),
            
            # Круассан с шоколадом
            Recipe(menu_item_id=menu_dict["Круассан с шоколадом"], inventory_id=inventory_dict["Мука пшеничная"], quantity_required=0.08),
            Recipe(menu_item_id=menu_dict["Круассан с шоколадом"], inventory_id=inventory_dict["Шоколад темный"], quantity_required=0.02),
            Recipe(menu_item_id=menu_dict["Круассан с шоколадом"], inventory_id=inventory_dict["Масло сливочное"], quantity_required=0.04),
            
            # Печенье овсяное
            Recipe(menu_item_id=menu_dict["Печенье овсяное"], inventory_id=inventory_dict["Мука пшеничная"], quantity_required=0.05),
            Recipe(menu_item_id=menu_dict["Печенье овсяное"], inventory_id=inventory_dict["Яйца куриные"], quantity_required=1),
            
            # Багет с лососем
            Recipe(menu_item_id=menu_dict["Багет с лососем"], inventory_id=inventory_dict["Лосось слабосоленый"], quantity_required=0.05),
            Recipe(menu_item_id=menu_dict["Багет с лососем"], inventory_id=inventory_dict["Сыр сливочный"], quantity_required=0.02),
            
            # Тирамису
            Recipe(menu_item_id=menu_dict["Тирамису"], inventory_id=inventory_dict["Сливки 33%"], quantity_required=0.1),
            Recipe(menu_item_id=menu_dict["Тирамису"], inventory_id=inventory_dict["Сыр сливочный"], quantity_required=0.05),
            Recipe(menu_item_id=menu_dict["Тирамису"], inventory_id=inventory_dict["Кофе зерновой арабика"], quantity_required=0.01),
            
            # Чизкейк
            Recipe(menu_item_id=menu_dict["Чизкейк"], inventory_id=inventory_dict["Сыр сливочный"], quantity_required=0.1),
            Recipe(menu_item_id=menu_dict["Чизкейк"], inventory_id=inventory_dict["Сливки 33%"], quantity_required=0.05),
            Recipe(menu_item_id=menu_dict["Чизкейк"], inventory_id=inventory_dict["Яйца куриные"], quantity_required=2),
            
            # Panna cotta
            Recipe(menu_item_id=menu_dict["Пanna cotta"], inventory_id=inventory_dict["Сливки 33%"], quantity_required=0.15),
            Recipe(menu_item_id=menu_dict["Пanna cotta"], inventory_id=inventory_dict["Молоко 3.2%"], quantity_required=0.05),
            
            # Фраппе
            Recipe(menu_item_id=menu_dict["Фраппе"], inventory_id=inventory_dict["Кофе зерновой арабика"], quantity_required=0.02),
            Recipe(menu_item_id=menu_dict["Фраппе"], inventory_id=inventory_dict["Молоко 3.2%"], quantity_required=0.15),
            Recipe(menu_item_id=menu_dict["Фраппе"], inventory_id=inventory_dict["Сахар"], quantity_required=0.01),
            
            # Айс-латте
            Recipe(menu_item_id=menu_dict["Айс-латте"], inventory_id=inventory_dict["Кофе зерновой арабика"], quantity_required=0.018),
            Recipe(menu_item_id=menu_dict["Айс-латте"], inventory_id=inventory_dict["Молоко 3.2%"], quantity_required=0.2),
            
            # Лимонад
            Recipe(menu_item_id=menu_dict["Лимонад"], inventory_id=inventory_dict["Лимоны"], quantity_required=0.1),
            Recipe(menu_item_id=menu_dict["Лимонад"], inventory_id=inventory_dict["Мята свежая"], quantity_required=0.005),
            Recipe(menu_item_id=menu_dict["Лимонад"], inventory_id=inventory_dict["Сахар"], quantity_required=0.02),
        ]
        
        for recipe in recipes:
            db.add(recipe)
        
        db.commit()
        print("Рецепты добавлены (47 рецептов)")
        
        # ============== 4. СОЗДАЕМ ЗАКАЗЫ (15 заказов) ==============
        # Создаем заказы с разными датами (последние 30 дней)
        orders = []
        statuses = ['Новый', 'Подтвержден', 'Готовится', 'Готов к выдаче', 'Выдан', 'Отменен']
        
        for i in range(1, 16):
            # Генерируем случайную дату в пределах последних 30 дней
            days_ago = random.randint(0, 30)
            order_date = datetime.now() - timedelta(days=days_ago)
            
            order = Order(
                customer_name=f"Гость {i}",
                phone=f"+7 (9{random.randint(10, 99)}) {random.randint(100, 999)}-{random.randint(10, 99)}-{random.randint(10, 99)}",
                status=random.choice(statuses),
                created=order_date,
                notes=f"Заказ на вынос" if i % 3 == 0 else None,
                total=0  # Временно 0, посчитаем после добавления позиций
            )
            db.add(order)
            db.flush()  # Получаем ID заказа без коммита
            orders.append(order)
        
        db.commit()
        print("Заказы созданы (15 заказов)")
        
        # ============== 5. ДОБАВЛЯЕМ ПОЗИЦИИ В ЗАКАЗЫ ==============
        # Список популярных напитков для добавления в заказы
        popular_dishes = [
            ("Эспрессо", 120.00),
            ("Капучино", 180.00),
            ("Латте", 200.00),
            ("Американо", 150.00),
            ("Раф", 220.00),
            ("Чай черный", 100.00),
            ("Круассан", 150.00),
            ("Маффин черничный", 180.00),
            ("Тирамису", 280.00),
            ("Чизкейк", 250.00),
        ]
        
        # Для каждого заказа добавляем 1-4 позиции
        order_totals = {}
        
        for order in orders:
            total = 0
            num_items = random.randint(1, 4)
            
            for _ in range(num_items):
                dish_name, price = random.choice(popular_dishes)
                quantity = random.randint(1, 3)
                
                order_item = OrderItem(
                    order_id=order.id,
                    menu_item_id=menu_dict[dish_name],
                    quantity=quantity,
                    price=price
                )
                db.add(order_item)
                total += price * quantity
            
            order_totals[order.id] = total
        
        db.commit()
        print("Позиции заказов добавлены")
        
        # ============== 6. ОБНОВЛЯЕМ СУММЫ ЗАКАЗОВ ==============
        for order in orders:
            order.total = order_totals[order.id]
        
        db.commit()
        print("Суммы заказов обновлены")
        
        # ============== 7. ОБНОВЛЯЕМ ДОСТУПНОСТЬ БЛЮД ==============
        # Импортируем RecipeRepository для обновления доступности
        from repositories.recipe_repository import RecipeRepository
        recipe_repo = RecipeRepository(db)
        
        # Обновляем доступность всех блюд
        for menu_item in menu_items_in_db:
            recipe_repo.update_menu_item_availability(menu_item.id)
        
        db.commit()
        
        print("=" * 50)
        print("ТЕСТОВЫЕ ДАННЫЕ УСПЕШНО ДОБАВЛЕНЫ:")
        print(f"- Меню: {len(menu_items)} позиций")
        print(f"- Склад: {len(inventory_items)} позиций")
        print(f"- Рецепты: {len(recipes)} позиций")
        print(f"- Заказы: {len(orders)} позиций")
        print("=" * 50)
        
    except Exception as e:
        print(f"Ошибка при добавлении данных: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
