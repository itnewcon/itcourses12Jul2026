Layouts & Responsive Design

Learning Objectives
    Understand responsive UI
    Use MediaQuery
    Use LayoutBuilder
    Build Adaptive layouts
    Create mobile + tablet UI
    Build resonsive product list

What is Responsive Design?
    we will solve a real-world problem.
    Apps run on different devices.
    Mobile
    Large Mobile
    Tablet
    Desktop

    If UI does not adjust properly, the app looks broken
    So we need responsive design

    Responsive UI means:
        UI automatically adjusts according to screen size.

    Example:
        Mobile → 1 column
        Tablet → 2 columns
        Desktop → 4 columns

MediaQuery
    it gies device screen information
    screen width
    screen height
    orientation

    Example:
        double width = MediaQuery.of(context).size.width;
        double height = MediaQuery.of(context).size.height;        


    import 'package:flutter/material.dart';

    class ScreenInfo extends StatelessWidget {
        @override
        Widget build(BuildContext context) {

            double width = MediaQuery.of(context).size.width;
            double height = MediaQuery.of(context).size.height;

            return Scaffold(
                appBar: AppBar(title: Text("Screen Info")),
                body: Center(
                    child: Text(
                        "Width: $width \n Height: $height",
                        style: TextStyle(fontSize:20),
                    ),
                ),
            );
        }
    }

    Note: MediaQuery.of(context)
          means get current device screen information.


industry standard breakpoints.

    Device	    Width
    Mobile	    < 600
    Tablet	    600 – 1024
    Desktop	    > 1024

    if (width < 600) {
    print("Mobile layout");
    } else {
    print("Tablet layout");
    }

Part 5 - Responsive UI Strategy
    Strategy used in real apps:
        Detect screen width
        Define breakpoints
        Change layout accordingly

    Example:
        Mobile → Column layout
        Tablet → Grid layout

Practical - Responsive Product List
    Create Product Model
        class Product {
            final String name;
            final double price;

            Product(this.name, this.price);
        }

    Sample Product Data
        List<Product> products = [
            Product("Laptop", 60000),
            Product("Phone", 20000),
            Product("Tablet", 30000),
            Product("Watch", 8000),
            Product("Headphones", 5000),
        ];


    Responsive Grid Layout
        import 'package:flutter/material.dart';

        class ProductList extends StatelessWidget {

            final List<Map<String, dynamic>> products = [
                {"name": "Laptop", "price": 60000},
                {"name": "Phone", "price": 20000},
                {"name": "Tablet", "price": 30000},
                {"name": "Watch", "price": 8000},
                {"name": "Headphones", "price": 5000},
            ];

             @override
            Widget build(BuildContext context) {

                double width = MediaQuery.of(context).size.width;

                int crossAxisCount = width < 600 ? 1 : 2;

                return Scaffold(
                    appBar: AppBar(title: Text("Products")),
                    body: GridView.builder(
                        itemCount: products.length,
                        gridDelegate: SilverGridDelegateWithFixedCrossAxisCount(
                            crossAxisCount: crossAxisCount,
                        ),
                        itemBuilder: (context, index){
                            var product = products[index];
                            return Card(
                                margin: EdgeInsets.all(10),
                                child: Column(
                                    mainAxisAlignment: MainAxisAlignment.center,
                                    children: [
                                        Text(
                                            product["name"],
                                            style: TextStyle(fontSize:18, fontWeight:FontWeight.bold),
                                        ),

                                        SizedBox(height:10),

                                        Text("${product["price"]}"),
                                        
                                        SizedBox(height:10),

                                        ElevatedButton(
                                            onPressed:(){},
                                            child: Text("Buy"),
                                        )

                                    ],
                                ),
                            );
                        }
                    ),
                );
            }
        }
                    
Tablet Layout Version
    Show sidebar
        if (width < 600) {
            return ProductListMobile();
        } else {
            return ProductListTablet();
        }

    Table Layout Example:
        // [Widget1] [Widget2] [Widget3]
        // Sidebar + Product Grid
        Row(  
          children: [
            // First Expanded (Sidebar)
            Expanded(
                /*
                    Take available space proportionally
                        flex:1 means:
                        Give 1 portion of space
                        from 1000px it will take 250 px
                */
                flex:1,   
                child:Container(
                    color:Colors.grey[200],
                    child:Center(child:Text("Categories")),
                ),
            ),
            Expanded(
                flex:3,  // meaning 750 px it will take because it will take 3 parts
                child:ProductGrid(),  // product grid UI.
            )
          ],
        )

This pattern is called Responsive Layout.
Apps adapt to screen size automatically.
    Example apps using this:
        Amazon
        Flipkart
        Netflix


Assignment:
    PRACTICE TASKS

    Create responsive login screen
    Create responsive dashboard
    Product grid
        mobile → 1 column
        tablet → 2 columns
        desktop → 4 columns