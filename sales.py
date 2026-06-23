import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name_items(self):
        return self.__name_items
    @property
    def number_items(self):
        return self.__number_items
    
    def add_item_to_cheque (self, name):
        if len(name) > 40 or len(name) == 0:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        elif name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        self.__name_items.append(name)
        self.__number_items += 1
    
    def delete_item_from_check (self, name):
        if name not in self.__name_items: 
            raise NameError('Позиция отсутствует в чеке')
        self.__name_items.remove(name)
        self.__number_items -= 1

    def check_amount(self):
        total = 0
        for i in self.__name_items:
            total += int(self.__item_price[i])
        if self.__number_items > 10:
            total -= total * 0.1
        return total
    
    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []
        for i in self.__name_items:
            if self.__tax_rate[i] == 20:
                twenty_percent_tax.append(i)
                total.append(self.__item_price[i])
        if len(self.__name_items) > 10:                           #Проверяем что всего в корзине было более 10 товаров
            return (sum(total) - sum(total) * 0.1) * 0.2
        return sum(total) * 0.2
    
    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []
        for i in self.__name_items:
            if self.__tax_rate[i] == 10:
                ten_percent_tax.append(i)
                total.append(self.__item_price[i])
        if len(self.__name_items) > 10:
            return (sum(total) - sum(total) * 0.1) * 0.1
        return sum(total) * 0.1

    def total_tax (self):
        return self.ten_percent_tax_calculation() + self.twenty_percent_tax_calculation()
    
    @staticmethod
    def get_telephone_number(telephone_number):
        if type(telephone_number) is not int:
            raise ValueError('Необходимо ввести цифры')
        elif len(str(telephone_number)) > 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        return '+7' + str(telephone_number)

kassa = OnlineSalesRegisterCollector()
print(kassa.get_telephone_number(123456790))