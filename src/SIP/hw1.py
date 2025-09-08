class CustomerDataClass:
    """Класс Customer - заказчик.
    """

    def __init__(self, customerId, customerName):
        """инициализация.

        Args:
            customerId: заказчик
            customerName: наименование заказчика
        """
        self.CustomerId = customerId
        self.CustomerName = customerName
        self.Orders = []

    def AddOrder(self, orderObject):
        """добавление заказа.

        Args:
            orderObject(OrderDataClass): заказ
        """        
        self.Orders.append(orderObject)

    def GetTotalAmount(self):
        """общая сумма заказов.

        Returns:
            сумма заказа
        """        # 
        total = 0
        for o in self.Orders:
            total = total + o.amount
        return total


class OrderDataClass:
    """Класс OrderDataClass - данные по заказу.
    """

    def __init__(self, orderId, amount):
        """создание класса

        Args:
            orderId: идентификатор заказа
            amount: сумма заказа
        """        
        self.orderId = orderId
        self.amount = amount


def CalculateDiscount(customerObj):
    """подпрограмма расчёта скидки.
    
    Returns:
        размер скидки
    """    
    totalAmount = customerObj.GetTotalAmount()
    if totalAmount > 1000:
        discount = totalAmount*0.1
    else:
        discount = 0
    return discount


def PrintCustomerReport(customerObj):
    """печать отчёта по заказчику.

    Args:
        customerObj (CustomerDataClass): заказчик
    """    
    print("Customer Report for:", customerObj.CustomerName)
    print("Total Orders:", len(customerObj.Orders))
    print("Total Amount:", customerObj.GetTotalAmount())
    print("Discount:", CalculateDiscount(customerObj))
    orderCnt = len(customerObj.Orders)
    if orderCnt <= 0:
        orderCnt = 1

    print("Average Order:", customerObj.GetTotalAmount()/orderCnt)
    

def MainProgram():
    """Главная программа.
       
    Создаёт заказчиков, заказы и выводит по ним отчёты
    """
    c1 = CustomerDataClass(1, "SAP Customer")
    o1 = OrderDataClass(101, 500)
    o2 = OrderDataClass(102, 800)
    c1.AddOrder(o1)
    c1.AddOrder(o2)

    PrintCustomerReport(c1)

    c2 = CustomerDataClass(2, "Empty Customer")
    PrintCustomerReport(c2)


MainProgram()
