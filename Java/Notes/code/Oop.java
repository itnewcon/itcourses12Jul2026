
class Person
{
    String name;
    int fees;

    Person()
    {
        name = "Guest";
        fees = 0;
    }

    Person(String x, int y)
    {
        name = x;
        fees = y;
    }

    void display()
    {
        System.out.println("Name: "+name);
        System.out.println("Fees: "+fees);
    }


}


class Student extends Person
{
    int marks;

    Student()
    {
        super();
        marks = 0;
    }

    Student(String name, int fees, int marks)
    {
        super(name, fees);
        this.marks = marks;        
    }


    void display()
    {
        super();
        System.out.println("Marks: "+marks);
    }
}
/* 
ob1
---------
  name = Kavya
  fees = 200
---------

ob2
---------
  name = Guest
  fees = 0
---------
*/
public class Oop {
    Person ob1 = new Person("Kavya",200); 
    Person ob2 = new Person();

    ob1.display();
    ob2.display();
}
