from __future__ import annotations

from dataclasses import dataclass
import sys
from app.users import User
from app.users.foreign_user import ForeignUser
from app.users.local_user import LocalUser

LOCAL_PHONE_PREFIX = "+7"


@dataclass(slots=True)
class ActiveCall:
    caller: User
    receiver: User

    @property
    def is_cross_border(self) -> bool:
        return type(self.caller) is not type(self.receiver)


class Switchboard:
    def __init__(self) -> None:
        self._active_calls: list[ActiveCall] = []

    def register_call(self, raw_call: str) -> ActiveCall:
        '''
        Метод должен принимать только 1 строку и возвращать класс ActiveCall.
        На входе строка должна быть вида "caller_id,caller_name,caller_phone,reciever_id,reciever_name,reciever_phone"

        Например: "1001,Иван Петров,+71234567890,1085,Адам Яковлев,+71255556666"
        '''
        raw_call = raw_call.strip().split(',')
        if raw_call != 6:
         raise ValueError("Ошибка")
        caller_id, caller_name, caller_phone, receiver_id, receiver_name, receiver_phone = raw_call
        if caller_phone.startswith(LOCAL_PHONE_PREFIX):
            caller = LocalUser(id=int(caller_id), name=caller_name, phone=caller_phone)
        else:
            caller = ForeignUser(id=int(caller_id), name=caller_name, phone=caller_phone)
        
        if receiver_phone.startswith(LOCAL_PHONE_PREFIX):
            receiver =LocalUser(id =int(receiver_id), name=receiver_name, phone=receiver_phone)
        else:
            receiver = ForeignUser(id=int(receiver_id), name=receiver_name, phone=receiver_phone)
        active_call = ActiveCall(caller=caller, receiver=receiver)
        self._active_calls.append(active_call)
        return active_call
        # if raw_call[2][0:2]==LOCAL_PHONE_PREFIX and raw_call[5][0:2]==LOCAL_PHONE_PREFIX:
        #     caller = lo(id=int(raw_call[0]), name=raw_call[1], phone=raw_call[2])
        #     reciever = User(id=int(raw_call[3]), name=raw_call[4], phone=raw_call[5])
        #     active_call = ActiveCall(caller=caller, receiver=reciever)
        #     self._active_calls.append(active_call)
        #     return active_call


    

    def get_active_calls_count(self) -> int:
        pass  # Удалите `pass` и пишите ваш код

    def get_cross_border_calls_count(self) -> int:
        pass  # Удалите `pass` и пишите ваш код

tst =Switchboard()
tst.register_call("1001,Иван Петров,+71234567890,1085,Адам Яковлев,+71255556666")