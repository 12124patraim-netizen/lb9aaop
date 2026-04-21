from abc import ABC, abstractmethod

# 1. СТАН (State)

class State(ABC):
    """Абстрактний базовий клас стану торгового автомата"""
    
    @property
    def context(self):
        return self._context

    @context.setter
    def context(self, context):
        self._context = context

    @abstractmethod
    def dispense(self):
        pass

# 2. КОНКРЕТНІ СТАНИ (Concrete States)

class ExactAmountState(State):
    """Стан: Видати покупцеві товар, видавати здачу не потрібно"""
    def dispense(self):
        print("[СТАН: Точна сума] -> Видаємо товар. Видавати здачу не потрібно.")


class ChangeProvidedState(State):
    """Стан: Видати покупцеві товар зі здачею"""
    def dispense(self):
        change = self.context.balance - self.context.price
        print(f"[СТАН: Є здача] -> Видаємо товар. Ваша здача: {change:.2f} грн.")


class InsufficientFundsState(State):
    """Стан: Покупець товар не отримає через відсутність достатньої суми"""
    def dispense(self):
        shortage = self.context.price - self.context.balance
        print(f"[СТАН: Бракує грошей] -> Товар не видано. Недостатньо коштів (бракує {shortage:.2f} грн).")

# 3. КОНТЕКСТ (Context)

class VendingMachine:
    """Торговий автомат, який змінює свою поведінку залежно від стану"""
    def __init__(self):
        self._state = None
        self.price = 0
        self.balance = 0

    def set_state(self, state: State):
        self._state = state
        self._state.context = self

    def process_transaction(self, price: float, balance: float):
        self.price = price
        self.balance = balance
        
        print(f"\n--- Нове замовлення: Ціна={self.price} грн, Внесено={self.balance} грн ---")
        
        # Динамічно змінюємо стан залежно від внесеної суми
        if self.balance == self.price:
            self.set_state(ExactAmountState())
        elif self.balance > self.price:
            self.set_state(ChangeProvidedState())
        else:
            self.set_state(InsufficientFundsState())
            
        # Делегуємо виконання дії поточному стану
        self._state.dispense()

# 4. КЛІЄНТСЬКИЙ КОД

if __name__ == "__main__":
    machine = VendingMachine()

    # Ситуація 1: Внесено рівно стільки, скільки коштує товар
    machine.process_transaction(price=25.0, balance=25.0)

    # Ситуація 2: Внесено більше грошей, ніж потрібно (потрібна здача)
    machine.process_transaction(price=30.0, balance=50.0)

    # Ситуація 3: Внесено недостатньо грошей
    machine.process_transaction(price=45.0, balance=20.0)