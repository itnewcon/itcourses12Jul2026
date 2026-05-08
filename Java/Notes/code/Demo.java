       import java.util.*;

       public class Demo
       {
          public static void main(String args[])
          {
              LinkedList<Integer> list = new LinkedList<>();
              list.add(10);
              list.add(20);
              list.add(30);

              System.out.println("Linked List elements: "+list);

              list.addFirst(5);
              list.addLast(40);
              System.out.println("Linked List after adding elements: "+list);

              list.remove(2);

              System.out.println("Linked List removeing 20 element: "+list);


          }
       }
