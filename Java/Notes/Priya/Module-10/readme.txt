Module 10 – Multithreading
    Multithreading is one of the most important topics in Advanced Java 
    because real-world applications perform multiple tasks at the same time.

    Examples:
        WhatsApp sends messages while downloading media
        Browser loads multiple tabs together
        Banking systems handle many users simultaneously
        Servers process thousands of requests at once

        Java provides built-in support for multithreading.


    1. What is a Thread?
        A Thread is a lightweight sub-process.

        A program can have:
            One thread → Single task
            Multiple threads → Multiple tasks simultaneously
        
        Real-life Example
            Imagine a restaurant:
                One cook doing everything → slow
                Multiple cooks handling different dishes → faster

        Similarly:
            Multiple threads improve performance

    2. Process vs Thread
        Process	                    Thread
        Independent program	        Small unit inside process
        Heavyweight	                Lightweight
        Separate memory	            Shared memory
        Slow communication	        Fast communication

        Example:
            Chrome browser = Process
            Each tab = Thread                

    3. Why Multithreading?
        Advantages
            1. Faster execution
                Multiple tasks run together.

            2. Better CPU utilization
                CPU remains busy.

            3. Background processing
                One task can run in background.

            4. Responsive applications
                GUI doesn't freeze.  

    4. Ways to Create Threads in Java
        Java provides 2 main approaches:
            Extend Thread class
            Implement Runnable interface                  

    5. Creating Thread using Thread Class
        Syntax
            class MyThread extends Thread {
                public void run() {
                    // task
                }
            }
        
        run() contains task logic
        start() starts thread execution            

    Simple Thread Program

        class MyThread extends Thread {

            public void run() {
                for(int i=1; i<=5; i++) {
                    System.out.println("Child Thread Running: " + i);
                }
            }
        }

        public class Demo {
            public static void main(String[] args) {

                MyThread t1 = new MyThread();

                t1.start();

                for(int i=1; i<=5; i++) {
                    System.out.println("Main Thread: " + i);
                }
            }
        }

        Output (order may vary)
            Main Thread: 1
            Child Thread Running: 1
            Main Thread: 2
            Child Thread Running: 2

        Because both threads execute simultaneously.            


6. Runnable Interface

    Preferred approach in Java.

    Why Runnable?

    Java does not support multiple inheritance.

    If class already extends another class:

    cannot extend Thread again

    So use Runnable.

    Syntax
        class MyTask implements Runnable {

            public void run() {

            }
        }

        Then pass object to Thread class.


        Hands-on 2 – Runnable Example
            class MyTask implements Runnable {
                public void run() {

                    for(int i=1; i<=5; i++) {
                        System.out.println("Runnable Thread: " + i);
                    }
                }
            }

            public class Demo {
                public static void main(String[] args) {
                    MyTask task = new MyTask();

                    Thread t1 = new Thread(task);

                    t1.start();
                }
            }

    Thread Class vs Runnable Interface
        Thread Class	                Runnable Interface
        Extends Thread	                Implements Runnable
        Less flexible	                More flexible
        Cannot extend another class	    Can extend another class
        Not preferred	                Preferred            

    7. Thread Lifecycle

A thread goes through different states.

    Thread Lifecycle States
    NEW  ->  Thread t = new Thread();
    RUNNABLE  ->  t.start();
    RUNNING   -> CPU executes thread.
    WAITING/BLOCKED  ->  Thread.sleep(1000);
            Thread waits for:
                another thread
                lock
                resource

    TERMINATED  -> Execution completed. 


Thread Lifecycle Diagram
    NEW → RUNNABLE → RUNNING → TERMINATED
                  ↑
             WAITING/BLOCKED       


8. sleep() Method
    Pauses thread execution.

    Example
        Thread.sleep(2000);
        pauses for 2 seconds             


    Hands-On
        class MyThread extends Thread {

            public void run() {

                for(int i=1; i<=5; i++) {
                    System.out.println(i);
                    try {
                        Thread.sleep(1000);
                    }
                        catch(Exception e) {
                    }
                }
            }
        }

        public class Demo {

            public static void main(String[] args) {

                MyThread t1 = new MyThread();

                t1.start();
            }
        }


9. join() Method
    Used to wait for another thread.
    Example
        t1.join();

    Main thread waits until t1 finishes.

    Hands-On:
        class MyThread extends Thread {
            public void run() {
                for(int i=1; i<=5; i++) {
                    System.out.println(i);

                }
            }
        }

        public class Demo {

            public static void main(String[] args) throws Exception {

                MyThread t1 = new MyThread();

                t1.start();

                t1.join();

                System.out.println("Main completed");
            }
        }

        