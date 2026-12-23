from abc import ABC, abstractmethod


class Observer(ABC):

    @abstractmethod
    def update(self , appname: str, status :str):
        print(f"Observing {appname} with status {status}")

class Email(Observer):
    def update(self, appname, status):
        print("sending email notification ")
        return super().update(appname, status)

class SMS(Observer):
    def update(self, appname, status):
        print("sending sms notification ")
        return super().update(appname, status)

class Teams(Observer):
    def update(self, appname, status):
        print("sending teams notification ")
        return super().update(appname, status)

# SUBJECT \PUBLISHER - need to maintain list of observers
# attach (add a observer)
# deattach ( remove a observer)
# notify ( update all observer)

class Pulisher:
    def __init__(self):
        self.observers =[]

    def attach(self, observer: Observer):
        self.observers.append(observer)

    def deattach(self, observer: Observer):
        self.observers.remove(observer)

    def notify(self,appname,status):
        for ob in self.observers:
            ob.update(appname,status)

    def update_status(self, app_name: str, status: str):
        print(f"\nApplication {app_name} changed to {status}")
        self.notify(app_name, status)

if __name__ =="__main__":
    pulisher = Pulisher()
    email = Email()
    sms = SMS()
    teams = Teams()
    pulisher.attach(email)
    pulisher.attach(sms)
    pulisher.attach(teams)

    pulisher.update_status("APP1","DOWN")
    pulisher.update_status("APP2","UP")
    pulisher.update_status("APP3","RUNNING")



