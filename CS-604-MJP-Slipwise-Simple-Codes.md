# CS-604-MJP — Slip-wise Simple Practical Codes

20 slips • beginner-friendly code • repeated questions marked

## SLIP 1 — I/O Decorator + Wi-Fi scan
**Java — I/O Decorator (repeated twice)**
```java
import java.io.*;
class Lower extends FilterInputStream {
    Lower(InputStream in) { super(in); }
    public int read() throws IOException {
        int c = super.read();
        return c == -1 ? -1 : Character.toLowerCase((char)c);
    }
}
public class Main {
    public static void main(String[] args) throws Exception {
        InputStream in = new Lower(new ByteArrayInputStream("HELLO JAVA".getBytes()));
        int c;
        while ((c = in.read()) != -1) System.out.print((char)c);
        in.close();
    }
}
```
**Arduino — Wi-Fi scan (ESP32, repeated twice)**
```cpp
#include <WiFi.h>
void setup() {
  Serial.begin(115200);
  int n = WiFi.scanNetworks();
  for (int i=0; i<n; i++) Serial.println(WiFi.SSID(i));
}
void loop() {}
```

## SLIP 2 — Singleton + Ultrasonic sensor
**Java — Singleton**
```java
class Singleton {
    private static Singleton obj;
    private Singleton() {}
    static synchronized Singleton getInstance() {
        if (obj == null) obj = new Singleton();
        return obj;
    }
}
public class Main {
    public static void main(String[] args) {
        Singleton a=Singleton.getInstance(), b=Singleton.getInstance();
        System.out.println(a==b);
    }
}
```
**Arduino — Distance and LED**
```cpp
int trig=9, echo=10, led=13;
void setup() {
  pinMode(trig,OUTPUT); pinMode(echo,INPUT);
  pinMode(led,OUTPUT); Serial.begin(9600);
}
void loop() {
  digitalWrite(trig,LOW); delayMicroseconds(2);
  digitalWrite(trig,HIGH); delayMicroseconds(10); digitalWrite(trig,LOW);
  long t=pulseIn(echo,HIGH);
  int d=t*0.034/2;
  Serial.println(d); digitalWrite(led,d<20); delay(300);
}
```

## SLIP 3 — Weather Observer + Vibration sensor
**Java — Observer (repeated twice)**
```java
import java.util.*;
class Weather extends Observable {
    float t,h,p;
    void setMeasurement(float a,float b,float c) {
        t=a; h=b; p=c; setChanged(); notifyObservers();
    }
}
class Display implements Observer {
    public void update(Observable o,Object x) {
        Weather w=(Weather)o;
        System.out.println(w.t+" "+w.h+" "+w.p);
    }
}
public class Main {
    public static void main(String[] args) {
        Weather w=new Weather(); w.addObserver(new Display());
        w.setMeasurement(30,70,1012);
    }
}
```
**Arduino — Vibration (repeated twice)**
```cpp
int sensor=2, led=13;
void setup(){ pinMode(sensor,INPUT); pinMode(led,OUTPUT); }
void loop(){ digitalWrite(led,digitalRead(sensor)==HIGH); }
```

## SLIP 4 — Pizza Factory + Finger detection
**Java — Factory Method (repeated twice)**
```java
abstract class Pizza {
    void prepare(){System.out.println("Prepare");}
    void bake(){System.out.println("Bake");}
    void cut(){System.out.println("Cut");}
    void box(){System.out.println("Box");}
}
class NYPizza extends Pizza {}
class ChicagoPizza extends Pizza {}
class Store {
    Pizza createPizza(String s) {
        if(s.equals("NY")) return new NYPizza();
        if(s.equals("Chicago")) return new ChicagoPizza();
        return null;
    }
    void orderPizza(String s) {
        Pizza p=createPizza(s);
        if(p!=null){p.prepare();p.bake();p.cut();p.box();}
    }
}
public class Main {
    public static void main(String[] args) {
        Store s=new Store(); s.orderPizza("NY"); s.orderPizza("Chicago");
    }
}
```
**Arduino — Finger detection (repeated twice)**
```cpp
int touch=2, led=13;
void setup(){pinMode(touch,INPUT);pinMode(led,OUTPUT);Serial.begin(9600);}
void loop(){
  if(digitalRead(touch)==HIGH){Serial.println("Finger detected");digitalWrite(led,HIGH);}
  else digitalWrite(led,LOW);
}
```

## SLIP 5 — Enumeration Adapter + Wi-Fi connection
**Java — Enumeration**
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        Vector<String> v=new Vector<>(); v.add("A"); v.add("B");
        Enumeration<String> e=v.elements();
        while(e.hasMoreElements()) System.out.println(e.nextElement());
    }
}
```
**Arduino — Wi-Fi connect (ESP32, repeated twice)**
```cpp
#include <WiFi.h>
const char* ssid="YOUR_WIFI";
const char* pass="YOUR_PASSWORD";
void setup(){
  Serial.begin(115200); WiFi.begin(ssid,pass);
  while(WiFi.status()!=WL_CONNECTED) delay(500);
  Serial.println("WiFi Connected");
}
void loop(){}
```

## SLIP 6 — Command Remote + Temperature alert
**Java — Command pattern**
```java
interface Command { void execute(); }
class Light {
    void on(){System.out.println("Light ON");}
    void off(){System.out.println("Light OFF");}
}
class LightOn implements Command {
    Light l; LightOn(Light x){l=x;}
    public void execute(){l.on();}
}
class LightOff implements Command {
    Light l; LightOff(Light x){l=x;}
    public void execute(){l.off();}
}
public class Main {
    public static void main(String[] args) {
        Light l=new Light(); new LightOn(l).execute(); new LightOff(l).execute();
    }
}
```
**Arduino — LM35 temperature (repeated twice)**
```cpp
void setup(){Serial.begin(9600);}
void loop(){
  int x=analogRead(A0);
  float temp=x*5.0*100/1023;
  Serial.println(temp);
  if(temp>30) Serial.println("High temperature");
  delay(1000);
}
```

## SLIP 7 — Undo Fan + LDR LED
**Java — Undo command**
```java
interface Command { void execute(); void undo(); }
class Fan {
    void high(){System.out.println("Fan HIGH");}
    void off(){System.out.println("Fan OFF");}
}
class FanCommand implements Command {
    Fan f; FanCommand(Fan x){f=x;}
    public void execute(){f.high();}
    public void undo(){f.off();}
}
public class Main {
    public static void main(String[] args) {
        FanCommand c=new FanCommand(new Fan()); c.execute(); c.undo();
    }
}
```
**Arduino — LDR LED brightness (repeated twice)**
```cpp
int led=9;
void setup(){pinMode(led,OUTPUT);}
void loop(){
  int x=analogRead(A0);
  int b=map(x,0,1023,255,0);
  analogWrite(led,b);
}
```

## SLIP 8 — Gumball State + Linux commands
**Java — State pattern**
```java
class Machine {
    boolean coin=false;
    void insertCoin(){coin=true;System.out.println("Coin inserted");}
    void turn(){
        if(coin){System.out.println("Gumball");coin=false;}
        else System.out.println("Insert coin");
    }
}
public class Main {
    public static void main(String[] args) {
        Machine m=new Machine(); m.turn(); m.insertCoin(); m.turn();
    }
}
```
**Raspberry Pi — Linux commands (repeated twice)**
```bash
ls
cd folder
touch a.txt
mv a.txt b.txt
rm b.txt
man ls
mkdir test
rmdir test
tar -cvf a.tar folder/
gzip a.tar
cat a.txt
more a.txt
less a.txt
ps
sudo cmd
crontab -e
chown user a.txt
chgrp group a.txt
ping google.com
```

## SLIP 9 — Spring HR + Python basics
**Java — Spring HR (requires Spring Core and beans.xml)**
```java
// Employee.java
public class Employee {
    public void show(){System.out.println("HR Employee");}
}
// Main.java
import org.springframework.context.ApplicationContext;
import org.springframework.context.support.ClassPathXmlApplicationContext;
public class Main {
    public static void main(String[] args) {
        ApplicationContext c=new ClassPathXmlApplicationContext("beans.xml");
        Employee e=(Employee)c.getBean("emp"); e.show();
    }
}
```
**Python — basic programs (repeated twice)**
```python
# Hello name
name=input("Name: ")
print("Hello",name)

# Arithmetic
a=int(input("First: ")); b=int(input("Second: "))
print(a+b,a-b,a*b)
if b!=0: print(a/b)
else: print("Cannot divide by zero")

# Word and character count
s=input("Enter sentence: ")
print("Characters:",len(s))
print("Words:",len(s.split()))

# Area of shapes
import math
shape=input("circle/rectangle/triangle: ")
if shape=="circle":
    r=float(input("Radius: ")); print(math.pi*r*r)
elif shape=="rectangle":
    l=float(input("Length: ")); w=float(input("Width: ")); print(l*w)
elif shape=="triangle":
    b=float(input("Base: ")); h=float(input("Height: ")); print(0.5*b*h)
```

## SLIP 10 — Duck Strategy + Python advanced
**Java — Strategy**
```java
interface Fly { void action(); }
interface Quack { void sound(); }
class FlyYes implements Fly { public void action(){System.out.println("Flying");} }
class QuackYes implements Quack { public void sound(){System.out.println("Quack");} }
class Duck {
    Fly f; Quack q;
    Duck(Fly a,Quack b){f=a;q=b;}
    void display(){f.action();q.sound();}
}
public class Main {
    public static void main(String[] args) {
        Duck d=new Duck(new FlyYes(),new QuackYes()); d.display();
    }
}
```
**Python — loops, exception, time and file**
```python
# Print name n times
name=input("Name: "); n=int(input("Count: "))
for i in range(n): print(name)

# Division by zero
try:
    a=int(input("Number: ")); b=int(input("Divide by: "))
    print(a/b)
except ZeroDivisionError:
    print("Cannot divide by zero")

# Print current time 10 times, 10 seconds apart
import time
from datetime import datetime
for i in range(10):
    print(datetime.now())
    time.sleep(10)

# Word count of each line in data.txt
with open("data.txt") as f:
    for line in f: print(len(line.split()))
```

## SLIP 11 — Heart Adapter + Raspberry Pi GPIO
**Java — Adapter**
```java
interface Beat { void beat(); }
class Heart { void heartBeat(){System.out.println("Heart beat");} }
class Adapter implements Beat {
    Heart h=new Heart();
    public void beat(){h.heartBeat();}
}
public class Main {
    public static void main(String[] args) { Beat b=new Adapter(); b.beat(); }
}
```
**Raspberry Pi Python — GPIO**
```python
# LED on/off
from gpiozero import LED
from time import sleep
led=LED(17); led.on(); sleep(5); led.off()

# Two switches and two LEDs
from gpiozero import LED, Button
led1=LED(17); led2=LED(27)
sw1=Button(2); sw2=Button(3)
while True:
    led1.value=sw1.is_pressed
    led2.value=sw2.is_pressed

# Read ON/OFF seconds from times.txt
from gpiozero import LED
from time import sleep
led=LED(17)
with open("times.txt") as f:
    on=float(f.readline()); off=float(f.readline())
for i in range(5):
    led.on(); sleep(on); led.off(); sleep(off)
```

## SLIP 12 — Car Decorator + Wi-Fi scan
**Java — Decorator**
```java
interface Car { void assemble(); }
class BasicCar implements Car { public void assemble(){System.out.println("Basic car");} }
class SportsCar implements Car {
    Car c; SportsCar(Car x){c=x;}
    public void assemble(){c.assemble();System.out.println("Sports car");}
}
class LuxuryCar implements Car {
    Car c; LuxuryCar(Car x){c=x;}
    public void assemble(){c.assemble();System.out.println("Luxury car");}
}
public class Main {
    public static void main(String[] args) {
        Car c=new LuxuryCar(new SportsCar(new BasicCar())); c.assemble();
    }
}
```
**Arduino — Wi-Fi scan:** Use the same ESP32 scan code from Slip 1. (Repeated twice.)

## SLIP 13 — Mobile Charger Adapter + Ultrasonic
**Java — Class Adapter**
```java
class Socket { int getVolt(){return 120;} }
class Adapter extends Socket {
    int get3V(){return getVolt()/40;}
    int get12V(){return getVolt()/10;}
}
public class Main {
    public static void main(String[] args) {
        Adapter a=new Adapter();
        System.out.println(a.get3V()); System.out.println(a.get12V());
        System.out.println(a.getVolt());
    }
}
```
**Arduino — Distance and LED:** Use the same ultrasonic code from Slip 2. (Repeated twice.)

## SLIP 14 — Command devices + Vibration
**Java — Command pattern:** Use the Light Command code from Slip 6.
**Arduino — Vibration detection:** Use the sensor code from Slip 3. (Repeated twice.)

## SLIP 15 — Home Theater Facade + Finger detection
**Java — Facade**
```java
class DVD { void on(){System.out.println("DVD ON");} }
class Sound { void on(){System.out.println("Sound ON");} }
class Projector { void on(){System.out.println("Projector ON");} }
class HomeTheater {
    DVD d=new DVD(); Sound s=new Sound(); Projector p=new Projector();
    void watch(){d.on();s.on();p.on();}
}
public class Main {
    public static void main(String[] args) { new HomeTheater().watch(); }
}
```
**Arduino — Finger detection:** Use the same code from Slip 4. (Repeated twice.)

## SLIP 16 — Number Observer + Wi-Fi connection
**Java — Observer**
```java
import java.util.*;
class NumberData extends Observable {
    int n;
    void setNumber(int x){n=x;setChanged();notifyObservers();}
}
class Display implements Observer {
    public void update(Observable o,Object x) {
        int n=((NumberData)o).n;
        System.out.println("Binary "+Integer.toBinaryString(n));
        System.out.println("Octal "+Integer.toOctalString(n));
        System.out.println("Hex "+Integer.toHexString(n));
    }
}
public class Main {
    public static void main(String[] args) {
        NumberData n=new NumberData(); n.addObserver(new Display()); n.setNumber(10);
    }
}
```
**Arduino — Wi-Fi connect:** Use the same ESP32 connection code from Slip 5. (Repeated twice.)

## SLIP 17 — Abstract Factory Shape + Temperature alert
**Java — Shape factory (simple factory demonstration)**
```java
interface Shape { void draw(); }
class Circle implements Shape { public void draw(){System.out.println("Circle");} }
class Square implements Shape { public void draw(){System.out.println("Square");} }
class Factory {
    Shape getShape(String s) {
        if(s.equals("circle")) return new Circle();
        return new Square();
    }
}
public class Main {
    public static void main(String[] args) {
        Shape s=new Factory().getShape("circle"); s.draw();
    }
}
```
**Arduino — LM35 temperature:** Use the same code from Slip 6. (Repeated twice.)

## SLIP 18 — Weather Station + LDR
**Java — Weather Observer:** Use the same code from Slip 3. (Repeated twice.)
**Arduino — LDR brightness:** Use the same code from Slip 7. (Repeated twice.)

## SLIP 19 — Pizza Factory + Linux commands
**Java — Pizza Factory:** Use the same code from Slip 4. (Repeated twice.)
**Raspberry Pi — Linux commands:** Use the same command list from Slip 8. (Repeated twice.)

## SLIP 20 — I/O Decorator + Python basics
**Java — I/O Decorator:** Use the same code from Slip 1. (Repeated twice.)
**Raspberry Pi — Python basics:** Use the same programs from Slip 9. (Repeated twice.)

## Quick viva
- Decorator: Adds extra features around an existing object.
- Singleton: Allows only one object of a class.
- Factory Method: Creates an object through a factory method.
- Adapter: Makes two different interfaces work together.
- Observer: Notifies observers when data changes.
- Command: Stores an action in an object; execute() runs it.
- State: Behaviour changes according to current state.
- Strategy: Allows behaviours to be changed.
- Facade: One simple method controls many parts.
- Arduino sensor: Detects a physical change such as light, heat or vibration.
- Ultrasonic sensor: Measures distance using sound waves.
- LDR: Resistance changes with light.
- GPIO: General Purpose Input/Output pins on Raspberry Pi.

**Notes:** Wi-Fi scan/connect requires an ESP32 or another Wi-Fi-capable board, not a basic Uno. Use your college lab's actual board, sensor module and pin connections. Java examples use simple names for easy learning; keep any exact names required by your examiner.
