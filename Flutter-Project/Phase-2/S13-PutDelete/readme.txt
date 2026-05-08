Put & Delete API (CRUD App)

Learning Objectives
    Understand PUT API (Update data)
    Understasnd DELETE API (Remove data)
    Build CRUD functionality
    Update UI dynamically
    Handle API responses

Till now we learned:
    GET -> Fetch Data
    POST -> create data

    Today we complete the cycle:

    PUT -> update data
    DELETE -> remove data

    This is called CRUD operations - used in every real app.

Part 2 - What is PUT API ?
    PUT is used to update existing data on server

    update user name
    update product price

    {
        "title": "Updated Title",
        "body":"Updated Content"
    }

Part 3 - What is DELETE API 
    DELETE is used to remove data from server

    Delete user
    Delete product

    API USED
        https://jsonplaceholder.typicode.com/posts


Build CRUD App (Update + Delete)
    Project Structure
        lib/
        ├── main.dart
        ├── post_screen.dart


    Step 1 - Create Screen
        import 'dart:convert';
        import 'package:flutter/material.dart';
        import 'package:http/http.dart' as http;

        class PostScreen extends StatefulWidget
        {
            @override
            _PostScreenState createState() => _PostScreenState();
        }

        class _PostSCreenState extends State<PostScreen> {
            List posts = [];
            bool isLoading = true;

            @override
            void initState(){
                super.initState();
                fetchPosts();
            }

            Future<void> fetchPosts() async {
                final response = await http.get(
                    Uri.parse("https://jsonplaceholder.typicode.com/posts")
                );

                if(response.statusCode == 200)
                {
                    setState((){
                        posts = json.decode(response.body);
                        isLoading = false;
                    });
                }
            }

            Future<void> updatePost() async {
                final response = await http.put(
                    Uri.parse("https://jsonplaceholder.typicode.com/posts/$id"),

                    headers:{
                        "Content-Type": "application/json"
                    },

                    body: json.encode({
                        "title":"Updated Title",
                        "body": "Updated Content"
                    }),

                );

                if(response.statusCode == 200)
                {
                    ScaffoldMessenger.of(context).showSnackBar(
                        SnackBar(content: Text("Post Updated")),
                    );
                }
            }


            Future<void> deletePost(int id) async{
                final response = await http.delete(
                    Uri.parse("https://jsonplaceholder.typicode.com/posts/$id")
                );

                if(response.statusCode == 200){
                    setState((){
                        posts.removewhere((post)=> post['id'] == id);
                    });

                    ScaffoldMessenger.of(context).showSnackBar(
                        SnackBar(content: Text("Post Delted")),
                    );
                }
            }

            @override
            Widget build(BuildContext context)
            {
                return Scaffold(
                    appBar: AppBar(
                        title: Text("CRUD App"),
                    ),

                    body: isLoading
                        ? Center(child: CircularProgressIndicator())
                        : ListView.builder(
                            itemCount: posts.length,
                            itemBuilder: (context, index){
                                var post = posts[index];

                                return Card(
                                    margin: EdgeInsets.all(10),
                                    child: ListTile(
                                        title: Text(post['title']),
                                        substitle: Text(post['body']),

                                        trailing: Row(
                                            mainAxisSize: MainAxisSize.min,
                                            children:[
                                                IconButton(
                                                    icon: Icon(Icons.edit, color:Colors.blue),
                                                    onPressed:(){
                                                        updatePost(post['id']);
                                                    },
                                                ),

                                                IconButton(
                                                    icon: Icon(Icons.delete, color: Colors.red),
                                                    onPressed:(){
                                                        deletePost(post['id']);
                                                    },
                                                ),
                                            ],

                                        ),
                                    ),
                                );
                            },
                        ),
                );
            }

        }

Step 2 - main.dart
    import 'package:flutter/material.dart';
    import 'post_screen.dart';

    void main() {
    runApp(MyApp());
    }

    class MyApp extends StatelessWidget {

        @override
        Widget build(BuildContext context) {

            return MaterialApp(
                debugShowCheckedModeBanner: false,
                home: PostScreen(),
            );

        }

    }        


Part 4 - How CRUD Works
    GET -> Fetch posts
    PUT -> Update post
    Delete -> Remove post

APP BEHAVIOR
    Update
    Click Edit
        → PUT request sent
        → "Post Updated" message
    
    Delete
    Click Delete
        → DELETE request sent
        → Item removed from UI

Note: jsonplaceholder API is fake
    → Data does NOT persist
    → Used for learning only        


TASKS
    Task 1
        Show confirmation dialog before delete

    Task 2
        Update UI after PUT (change title)

    Task 3
        Add Add Post (POST API)

    Task 4
        Navigate to Edit Screen

    Task 5
        Add Pull to Refresh