
Learning Objectives
    Understand Clean Architecture
    Understand Presentation Layer
    Understand Domain Layer
    Understand Data Layer
    Learn SOLID Principles
    Create professional project folder structure
    Setup base Flutter architecture

Until now we built flutter apps directly inside screens and providers

That works for small applications
    Large apps like:
        Banking Apps
        E-Commerce Apps
        Enterprise applicaitons

    need a clean and scalable architecture

Part 2 - What is Clean Architecture?

    Clean Architecture is a design pattern used to structure large applications.

    It separates the app into independent layers.

    Benefits:
        Easy to maintain
        Easy to test
        Easy to scale
        CLear separation logic

    Clean Architecture Layers
        The application is divided into three main layers.

        Presentation Layer
                ↓
        Domain Layer
                ↓
        Data Layer

        Each layer has specific responsibilities.
    
PART 3 – Presentation Layer
    The Presentation Layer is responsible for the UI.
    Presentation layer does not contain business logic.
    It only displays data and handles UI events.

    Examples:
        Screens
        Widgets
        State management
        User interaction

    Example files:
        screens
        widgets
        providers
        bloc
        controllers

    Example:
        LoginScreen
        ProductScreen
        CartScreen        

PART 4 – Domain Layer
    The Domain Layer is the core of the application.

    It contains:
        Business rules
        Entities
        Use cases

    Example:
        User login logic
        Add to cart logic
        Payment calculation        

    Domain layer is independent.
    It does not depend on Flutter.        

    Example structure:
        entities
        repositories
        usecases    

PART 5 – Data Layer
    The Data Layer handles data sources.

    Examples:
        REST APIs
        Firebase
        Local Database
        Shared Preferences

    Example responsibilities:
        API calls
        Database operations
        JSON parsing

    Example folders:
        models
        repositories
        datasources        

    Architecture Flow
        UI → UseCase → Repository → API

        Example:

        Login Screen
            ↓
        Login UseCase
            ↓
        User Repository
            ↓
        API Service        

Part 6 - Solid Principles        
    Clean Architecture follows SOLID principles
    SOLID improves code quality and maintainability

    S - Single Responsibility Principle
        Each class should have only one responsibility.

        Example:
        LoginService → handles login
        ApiService → handles API calls

    O – Open/Closed Principle

        Code should be open for extension but closed for modification.

        Example:
            Add new payment method
            without modifying existing code
    
    L – Liskov Substitution Principle
        Child classes should be able to replace parent classes.

        Example:
            Payment → CreditCardPayment
            Payment → UpiPayment

    I – Interface Segregation Principle
        Classes should not implement unnecessary methods.            

    D – Dependency Inversion Principle
        High-level modules should depend on abstractions.

        Example:
            UI depends on Repository interface
            not concrete API class        

Setup Clean Architecture Folder Structure

Now we create a professional Flutter project structure.            

Step 1 – Create Flutter Project

    Open terminal:
        flutter create clean_architecture_app

    Open in VS Code:
        code .

       Step 2 – Create Main Folder Structure

    Inside lib/ create:

        lib
        │
        ├── core
        ├── features
        ├── main.dart 

Step 3 – Create Core Folder

    The core folder contains shared utilities.

        core
        │
        ├── constants
        ├── network
        ├── error
        ├── utils

    Example:

        api_constants.dart
        network_service.dart
        failure.dart
        helpers.dart    

Step 4 – Create Features Folder
    Features contain individual modules.

    Example:

        features
        │
        ├── auth
        ├── products
        ├── cart

    Each feature follows Clean Architecture layers.

Step 5 – Feature Architecture

    Example:
        features
        │
        └── products
                │
                ├── presentation
                ├── domain
                └── data
Step 6 – Presentation Layer
    presentation
    │
    ├── screens
    ├── widgets
    └── providers

    Example:
        product_screen.dart
        product_card.dart
        product_provider.dart        

Step 7 – Domain Layer
    domain
    │
    ├── entities
    ├── repositories
    └── usecases

    Example:

        product.dart
        product_repository.dart
        get_products_usecase.dart     

Step 8 – Data Layer
    data
    │
    ├── models
    ├── repositories
    └── datasources

    Example:

    product_model.dart
    product_repository_impl.dart
    product_api_service.dart             

Final Folder Structure
    lib
    │
    ├── core
    │   ├── constants
    │   ├── network
    │   └── utils
    │
    ├── features
    │   └── products
    │        ├── presentation
    │        ├── domain
    │        └── data
    │
    └── main.dart      


Example Entity

    Inside:

        domain/entities/product.dart

    Example:

        class Product {

            final int id;
            final String title;

            Product({
                required this.id,
                required this.title,
            });

        }

    Entities represent pure business objects.


Example Use Case
        domain/usecases/get_products.dart

    Example:

        class GetProducts {

            final ProductRepository repository;

            GetProducts(this.repository);

            Future<List<Product>> call() {
                return repository.getProducts();
            }

        }

    Use cases contain business logic.

Example Repository Interface
    domain/repositories/product_repository.dart

    Example:

        abstract class ProductRepository {

            Future<List<Product>> getProducts();

        }

    This defines contract between layers.    

Example Repository Implementation

    Inside data layer:

        data/repositories/product_repository_impl.dart

    Example:

    class ProductRepositoryImpl implements ProductRepository {

        @override
        Future<List<Product>> getProducts() {

            // API call logic here

            throw UnimplementedError();

        }

    }    

You now have professional Flutter architecture used in:

    enterprise apps

    production apps

    scalable apps


Practice Tasks
    Create auth feature folder
    features/auth
    Create login entity
    Create login usecase
    Create login repository

Interview Questions

1 What is Clean Architecture?
2 What are Presentation, Domain, Data layers?
3 What are SOLID principles?
4 What is repository pattern?
5 Why is Clean Architecture important?    

