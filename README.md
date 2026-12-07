# case-and-connect-wholesalers

![Mockup](home/static/images/mockups.webp)

## Live Site
Live Website:
https://case-connect-wholesalers-ce5fe481ff43.herokuapp.com/

Repository:
https://github.com/tadavis25/case-and-connect-wholesalers

Django Administration
The Django administration panel is used by authorised administrators to manage products, categories, users and orders.

The administration area is restricted to authorised staff accounts.

1. ## [Project Overview](#project-overview)
   - [Purpose](#purpose)
   - [Business Model](#business-model)

2. ## [User Experience](#user-experience)
   - [Target Audience](#target-audience)
   - [User Goals](#user-goals)
   - [Site Owner Goals](#site-owner-goals)
   - [User Stories](#user-stories)
   - [MoSCoW Prioritisation](#moscow-prioritisation)

3. ## [Design](#design)
   - [Colour Scheme](#colour-scheme)
   - [Colour Contrast Testing](#colour-contrast-testing)
   - [Typography](#typography)
   - [Images](#images)
   - [Wireframes](#wireframes)
      - [Mobile Wireframes](#mobile-wireframes-375px)
      - [Tablet Wireframes](#tablet-wireframes-768px)
      - [Desktop Wireframes](#desktop-wireframes-1440px) 
      - [404 Page Not Found](#404-page-not-found)

4. ## [Features](#features)
   - [Navigation Bar](#navigation-bar)
   - [Home Page](#home-page)
   - [Shop All](#shop-all)
   - [Product Details](#product-details)
   - [Shopping Bag](#shopping-bag)
   - [Checkout](#checkout)
   - [Order Confirmation](#order-confirmation)
   - [Registration](#registration)
   - [Login](#login)
   - [My Account](#my-account)
   - [Edit Account Details](#edit-account-details)
   - [Sign Out](#sign-out)
   - [Why Us](#why-us)
   - [Footer](#footer)
   - [Future Features](#future-features)

5. ## [Database Design](#database-design)
   - [Models](#models)
   - [Entity Relationship Diagram (ERD)](#entity-relationship-diagram-erd)
   - [Database Development](#database-development)

6. ## [Technologies Used](#technologies-used)
   - [Languages](#languages)
   - [Frameworks and Libraries](#frameworks-and-libraries)
   - [Databases](#databases)
   - [Stripe](#stripe)
   - [Tools and Platforms](#tools-and-platforms)

7. ## [Testing](#testing)
   - [W3C HTML Validation](#w3c-html-validation)
   - [W3C CSS Validation](#w3c-css-validation)
   - [JavaScript Validation](#javascript-validation)
   - [Python Validation](#python-validation)
   - [WAVE Accessibility Testing](#wave-accessibility-testing)
     - [WAVE Testing Results](#wave-testing-results)
     - [WAVE Alerts and Improvements](#wave-alerts-and-improvements)
     - [WAVE Testing Evidence](#wave-testing-evidence)
   - [Lighthouse Testing](#lighthouse-testing)
     - [Mobile Lighthouse Testing](#mobile-lighthouse-testing)
     - [Mobile Lighthouse Evidence](#mobile-lighthouse-evidence)
     - [Desktop Lighthouse Testing](#desktop-lighthouse-testing)
     - [Desktop Lighthouse Evidence](#desktop-lighthouse-evidence)
     - [Lighthouse Issues and Fixes](#lighthouse-issues-and-fixes) 
   - [Manual Testing](#manual-testing)
     - [Shopping Bag Functionality Testing](#shopping-bag-functionality-testing)
       - [Updated Wholesale Quantity Testing](#updated-wholesale-quantity-testing)
     - [Stripe Payment Testing](#stripe-payment-testing)
     - [Stock Management Testing](#stock-management-testing)
     - [Checkout Bag Changes Testing](#checkout-bag-changes-testing)
     - [My Account Manual Testing](#my-account-manual-testing)
     - [Custom 404 Error Page Testing](#custom-404-error-page-testing)
   - [Automated Testing](#automated-testing)
     - [Shopping Bag Automated Tests](#shopping-bag-automated-tests)
     - [Checkout Automated Tests](#checkout-automated-tests)
   - [Live Website Testing](#live-website-testing)
     - [Live Product and Image Testing](#live-product-and-image-testing)
     - [Live Checkout and Order Testing](#live-checkout-and-order-testing)
   - [User Feedback Testing](#user-feedback-testing)
   - [Responsive Testing](#responsive-testing)

8. ## [Bugs and Fixes](#bugs-and-fixes)
   - [Resolved Issues](#resolved-issues)

9. ## [Security and Payment Integration](#security-and-payment-integration)
   - [Stripe Webhooks](#stripe-webhooks)
   - [Duplicate Order Prevention](#duplicate-order-prevention)
   - [Security](#security)
   - [Further Testing Required](#further-testing-required)

10. ## [Deployment](#deployment)
    - [Heroku Deployment](#heroku-deployment)
    - [Environment Variables](#environment-variables)
    - [Local Deployment](#local-deployment)

11. ## [Credits](#credits)
    - [Code and Learning Resources](#code-and-learning-resources)
    - [Images and Icons](#images-and-icons)
    - [Acknowledgements](#acknowledgements)

12. ## [Reflections](#reflections)



## Project Overview

### Purpose

Case & Connect Wholesalers is a full-stack e-commerce website designed to provide independent retailers with a convenient way to browse and purchase technology accessories, including phone cases, chargers, phone grips & stands and tech essentials.

The purpose of the website is to provide a straightforward, user-friendly shopping experience, allowing customers to browse products, manage their shopping bag, complete payments through Stripe and view their order history.

This website was developed as an educational project and is not intended for commercial use.

#### Business Model

Case & Connect Wholesalers follows a Business-to-Business (B2B) e-commerce model, targeting independent retailers looking to purchase technology accessories for resale.

The business model is based on generating revenue through the sale of wholesale products. Customers can browse the product catalogue, select quantities based on their business requirements, manage their shopping bag and complete purchases through Stripe.

The website aims to offer a convenient ordering process, competitive pricing and easy access to product information and order history.

## User Experience

### Target Audience

The target audience for Case & Connect Wholesalers includes independent retailers, small business owners and online sellers looking to purchase technology accessories for resale.

The website is designed for customers who require a straightforward ordering process, clear product information, flexible order quantities and easy access to their order history.

The responsive design allows customers to access the website from desktop, tablet and mobile devices.

### User Goals

- Easily navigate the website and browse available products.
- View clear product descriptions, images and prices.
- Select product quantities and add items to the shopping bag.
- Update quantities or remove unwanted items before checkout.
- Complete purchases through a secure payment process using Stripe.
- Register and log in to a personal account.
- View previous orders and manage account details.
- Receive confirmation after completing a successful purchase.
- Access the website across mobile, tablet and desktop devices.

### Site Owner Goals

- Provide a professional and user-friendly wholesale e-commerce website.
- Display accurate product information, pricing and stock availability.
- Manage products, categories and customer orders through the Django admin panel.
- Provide a secure and reliable payment process using Stripe.
- Prevent duplicate orders and payments.
- Maintain accurate customer and order records.
- Provide a responsive and accessible website across different devices.
- Encourage repeat purchases by providing a positive customer experience.

### User Stories

During the initial stages of development, I overlooked creating my user stories. These were added to GitHub Issues later in the development process to document the project requirements and functionality.

In future projects, I would ensure that user stories are created before development begins to improve project planning, prioritisation and progress tracking.

[View User Stories](https://github.com/tadavis25/case-and-connect-wholesalers/issues)

#### Story 1 - Browse Products

- As a customer, I want to browse all available products so that I can see what Case & Connect Wholesalers offers.

**Acceptance Criteria**

- Customers can access the Shop All page.
- Products display with their images, names and prices.
- Customers can select a product to view more details.

#### Story 2 - Search Products

- As a customer, I want to search for products by name or keyword so that I can quickly find the items I need.

**Acceptance Criteria**

- Customers can enter a product name or keyword in the search bar.
- Matching products are displayed in the search results.
- A helpful message appears when no matching products are found.

#### Story 3 - Browse Products by Category

 - As a customer, I want to browse products by category so that I can quickly find the type of accessories I need.

**Acceptance Criteria**

- Customers can browse products using the available categories.
- Selecting a category displays products belonging to that category.
- Customers can select a product to view its details.

#### Story 4 - Customer Registration

- As a customer, I want to register for an account so that I can access my account details and view my order history.

**Acceptance Criteria**

- Customers can access the registration page.
- Customers can create an account using the registration form.
- Customers can log in after registering.
- Registered customers can access My Account.
- Customers can register without submitting a trade application.

#### Story 5 - Customer Login and Logout

- As a registered customer, I want to log in and out of my account securely so that I can access my personal information and protect my account.

**Acceptance Criteria**

- Registered customers can log in using valid credentials.
- Incorrect login credentials display an error message.
- Logged-in customers can access My Account.
- Unauthenticated customers are redirected to the login page when accessing protected account pages.
- Customers can log out successfully.

#### Story 6 - Manage Customer Account Details

- As a registered customer, I want to view and update my account details so that my personal information and delivery address remain accurate.

**Acceptance Criteria**

- Logged-in customers can access their My Account page.
- Customers can view their saved account details.
- Customers can edit and save their personal information and delivery address.
- Updated details remain saved after refreshing the page.
- Previously saved details appear when reopening the edit form.

#### Story 7 - Manage Shopping Bag

- As a customer, I want to manage products in my shopping bag so that I can review and adjust my order before checkout.

**Acceptance Criteria**

- Customers can add products to their shopping bag.
- Customers can view the products and quantities in their bag.
- Customers can update product quantities.
- Customers can remove unwanted products.
- The shopping bag total updates correctly when quantities change or products are removed.
- An appropriate message is displayed when the shopping bag is empty.

#### Story 8 - Wholesale Minimum Order Quantity

- As a wholesale customer, I want to order products in quantities of at least 10 units so that I can meet the company's minimum order requirements.

**Acceptance Criteria**

- Customers must select a minimum quantity of 10 units per product.
- Quantities below 10 are rejected.
- Customers cannot order more units than the available stock.
- Valid quantities can be added to the shopping bag.

#### Story 9 - Secure Checkout with Stripe

- As a customer, I want to complete my order using a secure payment system so that I can purchase wholesale products safely.

**Acceptance Criteria**

- Customers can access checkout from their shopping bag.
- Customers can enter their contact and delivery information.
- Required checkout fields are validated.
- Customers can enter payment details using Stripe.
- Successful payments display an order confirmation message and order number.
- The shopping bag is cleared after a successful payment.

#### Story 10 - View Order History

- As a registered customer, I want to view my previous orders so that I can keep track of my purchases.

**Acceptance Criteria**

- Logged-in customers can access My Account.
- Completed orders appear in the Recent Orders section.
- Customers can view their previous order information.
- An appropriate message appears when no previous orders exist.
- Order history remains available after refreshing the page.

#### Story 11 - Duplicate Order Prevention

- As a customer, I want my payment to create only one order so that I am not charged or recorded multiple times for the same purchase.

**Acceptance Criteria**

- Repeated checkout submissions should not create duplicate orders for the same purchase.
- Stripe idempotency keys are used when creating PaymentIntents.
- Refreshing the payment confirmation page does not create another order.
- Completed orders appear only once in Recent Orders.

#### Story 12 - Password Reset

- As a registered customer, I want to reset my password if I forget it so that I can regain access to my account.

**Acceptance Criteria**

- Customers can access the password reset page from the login page.
- Customers can submit a password reset request using their email address.
- A confirmation page appears after submitting the request.
- Customers can follow a valid reset link to set a new password - Not Yet Implemented
- Customers can log in using their new password.

#### Story 13 - Product Details

- As a customer, I want to view detailed product information so that I can make informed decisions before purchasing wholesale accessories.

**Acceptance Criteria**

- Customers can select a product to open its details page.
- Product images, names, prices and descriptions are displayed.
- Customers can select the quantity they wish to purchase.
- Customers can add their selected quantity to the shopping bag.

#### Story 14 - Order Confirmation

- As a customer, I want to receive confirmation after completing my payment so that I know my order has been placed successfully.

**Acceptance Criteria**

- A confirmation page appears after a successful Stripe payment.
- A successful payment message is displayed.
- The customer's order number appears on the confirmation page.
- The shopping bag is cleared after successful payment.
- Customers can continue shopping after completing their order.

#### Story 15 - Responsive Design

- As a customer, I want to use the website on different screen sizes so that I can browse products and place orders on my preferred device.

**Acceptance Criteria**

- The website displays correctly on mobile, tablet and desktop screens.
- Navigation remains accessible on smaller screens.
- Product images, cards and text adjust to different screen sizes.
- Shopping bag and checkout forms remain usable on mobile devices.
- No unwanted horizontal scrolling or overlapping content occurs.

#### Story 16 - Company Contact Information

- As a customer, I want to find the company's contact information easily so that I know how to get assistance with products, orders or account enquiries.

**Acceptance Criteria**

- Company contact information is displayed in the website footer.
- A support email address is clearly displayed.
- The company location is included.
- Contact information is accessible from all main pages.
- The footer displays correctly on mobile, tablet and desktop devices.

### MoSCoW Prioritisation

The MoSCoW prioritisation method was used to categorise user stories according to their importance. Priority labels were assigned to each user story in GitHub Issues to distinguish essential functionality from desirable features and future enhancements.

#### Must Have
 - Story 1 - Browse Products
 - Story 3 - Browse Products by Category
 - Story 4 - Customer Registration
 - Story 5 - Customer Login and Logout
 - Story 6 - Manage Customer Account Details
 - Story 7 - Manage Shopping Bag
 - Story 8 - Wholesale Minimum Order Quantity
 - Story 9 - Secure Checkout with Stripe
 - Story 11 - Duplicate Order Prevention
 - Story 13 - Product Details
 - Story 14 - Order Confirmation
 - Story 15 - Responsive Design
 

#### Should Have
- Story 2 - Search Products
- Story 10 - View Order History
- Story 12 - Password Reset
- Story 16 - Company Contact Information

#### Could Have
- No user stories assigned to this category.

#### Won't Have
- No user stories assigned to this category.

## Design

### Colour Scheme

The original colour scheme for Case & Connect Wholesalers featured sage green. However, during development, the primary colour was changed to light blue to create a modern and professional appearance that better suited the technology accessories business.

Light grey was used for the navigation bar and card backgrounds, providing a subtle contrast against the white page backgrounds. Black was used for the footer, complemented by light blue elements to maintain consistency with the overall colour scheme.

The combination of light blue, light grey, white and black creates a clean, balanced and cohesive visual identity throughout the website.

Case & Connect Wholesalers — Colour Palette

![Colour Palette](home/static/images/colour-palette.png)

#### Colour Contrast Testing

Colour contrast testing was carried out to assess the
readability and accessibility of the website's colour
combinations against WCAG accessibility guidelines.

<details>
<summary>View Colour Contrast Testing Results</summary>

**Black**

![Black Contrast](home/static/images/ratio-color-black.png)

**Light Blue**

![Light Blue Contrast](home/static/images/ratio-color-lightblue.png)

**Light Grey**

![Light Grey Contrast](home/static/images/ratio-color-lightgrey.png)

**Pale Blue**

![Pale Blue Contrast](home/static/images/ratio-color-pale-blue.png)

**Royal Blue**

![Royal Blue Contrast](home/static/images/ratio-color-royal-blue.png)

**White**

![White Contrast](home/static/images/ratio-color-white.png)

</details>

### Typography

The website uses Bootstrap's default system font stack, which provides a clean, modern and professional appearance.

Segoe UI is displayed on Windows devices, while other operating systems use their respective system fonts. Bold headings create a clear visual hierarchy, helping users distinguish between sections and navigate the website easily.

System fonts also avoid the need to download external font files.

### Images

All product and promotional images used throughout Case & Connect Wholesalers were AI generated using Adobe Firefly.

The images were created to maintain a consistent visual style and complement the website's modern and professional design.

Product images are hosted using Cloudinary, allowing them to be stored and displayed on the deployed Heroku website.

### Wireframes

Wireframes were created using Figma to plan the layout, structure and navigation of Case & Connect Wholesalers. Designs were produced for mobile, tablet and desktop screen sizes to ensure a responsive and consistent user experience across different devices.

The wireframes provided a visual guide throughout the development process, helping to establish the placement of key features, content and navigation elements. Some design elements were refined during development to improve usability, accessibility and the overall appearance of the website.

#### Mobile Wireframes (375px)

<details>
<summary>View Mobile Wireframes</summary>

**Home Page**

![Mobile Home 1](home/static/images/mobile-375-home1-wireframe.png)

![Mobile Home 2](home/static/images/mobile-375-home2-wireframe.png)

**Shop All**

![Mobile Shop All](home/static/images/mobile-375-shop-all-wireframe.png)

**Why Us**

![Mobile Why Us](home/static/images/mobile-375-why-us-wireframe.png)

**My Account**

![Mobile My Account](home/static/images/mobile-375-my-account-wireframe.png)

**Shopping Bag**

![Mobile Shopping Bag](home/static/images/mobile-375-shopping-bag-wireframe.png)

**Login**

![Mobile Login](home/static/images/mobile-375-login-wireframe.png)

**Register**

![Mobile Register](home/static/images/mobile-375-register-wireframe.png)

**Checkout**

![Mobile Checkout](home/static/images/mobile-375-checkout-wireframe.png)

</details>

#### Tablet Wireframes (768px)

<details>
<summary>View Tablet Wireframes</summary>

**Home Page**

![Tablet Home 1](home/static/images/tablet-768-home1-wireframe.png)

![Tablet Home 2](home/static/images/tablet-768-home2-wireframe.png)

**Shop All**

![Tablet Shop All](home/static/images/tablet-768-shop-all-wireframe.png)

**Why Us**

![Tablet Why Us](home/static/images/tablet-768-why-us-wireframe.png)

**My Account**

![Tablet My Account](home/static/images/tablet-768-my-account-wireframe.png)

**Shopping Bag**

![Tablet Shopping Bag](home/static/images/tablet-768-shopping-bag-wireframe.png)

**Login**

![Tablet Login](home/static/images/tablet-768-login-wireframe.png)

**Register**

![Tablet Register](home/static/images/tablet-768-register-wireframe.png)

**Checkout**

![Tablet Checkout](home/static/images/tablet-768-checkout-wireframe.png)

</details>

#### Desktop Wireframes (1440px)

<details>
<summary>View Desktop Wireframes</summary>

**Home Page**

![Desktop Home 1](home/static/images/desktop-1440-home1-wireframe.png)

![Desktop Home 2](home/static/images/desktop-1440-home2-wireframe.png)

**Shop All**

![Desktop Shop All](home/static/images/desktop-1440-shop-all-wireframe.png)

**Why Us**

![Desktop Why Us](home/static/images/desktop-1440-why-us-wireframe.png)

**My Account**

![Desktop My Account](home/static/images/desktop-1440-my-account-wireframe.png)

**Shopping Bag**

![Desktop Shopping Bag](home/static/images/desktop-1440-shopping-bag-wireframe.png)

**Login**

![Desktop Login](home/static/images/desktop-1440-login-wireframe.png)

**Register**

![Desktop Register](home/static/images/desktop-1440-register-wireframe.png)

**Checkout**

![Desktop Checkout](home/static/images/desktop-1440-checkout-wireframe.png)

</details>

#### 404 Page Not Found

<details>
<summary>View 404 Wireframes</summary>

**Mobile**

![Mobile 404 Wireframe](home/static/images/mobile-404-wireframe.png)

**Tablet**

![Tablet 404 Wireframe](home/static/images/tablet-404-wireframe.png)

**Desktop**

![Desktop 404 Wireframe](home/static/images/desktop-404-wireframe.png)

</details>


## Features

### Navigation Bar

The navigation bar is displayed throughout the website, providing users with easy access to the main pages and features.

- The website logo allows users to return to the homepage.
- Navigation links provide access to Home, Shop All and Why Us.
- Login and registration options are available to unauthenticated users.
- Registered users can access their account and order history after logging in.
- The shopping bag icon allows users to access their bag and displays the number of different products added.
- The navigation bar adapts to different screen sizes to provide a responsive browsing experience.

<details>
<summary>Desktop Navigation Bar - Logged In</summary>

![Logged In Navbar](home/static/images/navbar-logged-in.png)

</details>

<details>
<summary>Desktop Navigation Bar - Logged Out</summary>

![Logged Out Navbar](home/static/images/navbar-logged-out.png)

</details>

<details>
<summary>Mobile Navigation Bar - Expanded Menu</summary>

![Mobile Navbar](home/static/images/navbar-opened-menu.png)

</details>

### Home Page

The homepage introduces Case & Connect Wholesalers and provides users with an overview of the business and its product range.

- The hero section introduces the business and its purpose.
- Call-to-action buttons encourage users to browse products or open a trade account.
- Product category cards allow users to browse specific product ranges.
- The bestsellers section showcases selected products.
- The homepage uses a responsive layout to accommodate desktop, tablet and mobile devices.

<details>
<summary>Hero Section</summary>

![Hero Section](home/static/images/hero-image1.png)

</details>

<details>
<summary>Shop by Category</summary>

![Shop by Category](home/static/images/homepage-categories.png)

</details>

<details>
<summary>Proven Sellers</summary>

![Proven Sellers](home/static/images/homepage-proven-sellers.png)

</details>

### Shop All

The Shop All page allows customers to browse the full range of wholesale products available on the website.

- Products are displayed in a structured card layout.
- Category filters allow customers to browse specific product ranges.
- The search functionality allows users to find products quickly.
- Product cards display images, product names and prices.
- Customers can select a product to view further information.
- A message is displayed when no products match the search criteria.
- The product grid adapts to different screen sizes.

<details>
<summary>Shop All Page</summary>

![Shop All Page](home/static/images/shop-all.png)

</details>

<details>
<summary>Category Filtering</summary>

![Category Filtering](home/static/images/shop-all-filter.png)

</details>

<details>
<summary>Product Search Results</summary>

![Product Search Results](home/static/images/shop-all-search.png)

</details>

### Product Details

The Product Details page provides customers with further information about their selected product before placing an order.

- A larger product image allows customers to view the product clearly.
- Product information includes the name, description, price and available stock.
- Quantity controls allow customers to increase or decrease their desired order quantity.
- A minimum order quantity of 10 units supports the wholesale business model.
- Stock validation prevents customers from ordering more than the available quantity.
- The Add to Order button allows customers to add products to their shopping bag.
- A confirmation message provides feedback when a product is successfully added.

<details>
<summary>Product Details Page</summary>

![Product Details](home/static/images/product-details.png)

</details>

### Shopping Bag

The shopping bag allows customers to review and manage their selected products before proceeding to checkout.

- Displays product images, names, prices and quantities.
- Allows customers to update quantities or remove products.
- Calculates individual subtotals and the overall order total.
- Enforces the minimum wholesale order quantity of 10 units per product.
- Provides options to continue shopping or proceed to checkout.

<details>
<summary>Shopping Bag</summary>

![Shopping Bag](home/static/images/product-added.png)

</details>

### Checkout

The checkout page provides a secure and straightforward process for customers to complete their wholesale orders.

- Allows customers to enter their contact and delivery information.
- Displays an order summary with product quantities and the total cost.
- Uses Stripe to securely process payments in test mode.
- Validates required fields before completing the order.
- Prevents duplicate orders from being created after successful payment.
- Redirects customers to the order confirmation page following successful payment.

<details>
<summary>Checkout Page</summary>

![Checkout Page](home/static/images/checkout.png)

</details>

### Order Confirmation

The order confirmation page reassures customers that their order has been successfully placed and payment has been received.

- Displays a unique order number.
- Displays the Payment Confirmed status.
- Provides a summary of the purchased products and order total.
- Clears the shopping bag following successful payment.
- Prevents duplicate orders when the confirmation page is refreshed.

<details>
<summary>Order Confirmation Page</summary>

![Order Confirmation](home/static/images/order-confirmation.png)

</details>

### Registration

The registration page allows new customers to create a trade account.

- Allows customers to register using their account details.
- Validates required fields during registration.
- Prevents registration using an existing email address.
- Displays an error message when passwords do not match.
- Includes a password visibility toggle, allowing users to check their password before submitting.
- Provides a link to the login page for existing customers.

<details>
<summary>Registration Page</summary>

![Registration Page](home/static/images/registration.png)

</details>

### Login

The login page allows existing customers to securely access their trade accounts.

- Allows registered customers to enter their login credentials.
- Includes a password visibility toggle to help users check their password.
- Displays an error message when incorrect login credentials are entered.
- Provides a link to the registration page for new customers.
- Allows authenticated customers to access their account details and order history.

<details>
<summary>Login Page</summary>

![Login Page](home/static/images/login1.png)

</details>

### My Account

The My Account page allows registered customers to manage their account information and review their order history.

- Displays the customer's account information.
- Displays previous orders directly on the My Account page.
- Allows customers to review their order history.
- Provides an option to edit account details.
- Restricts access to authenticated users.

<details>
<summary>My Account Page</summary>

![My Account](home/static/images/my-account.png)

</details>

### Edit Account Details

The Edit Account Details page allows registered customers to update their personal and account information.

- Displays the customer's existing account details.
- Allows customers to update their information.
- Validates the information entered before saving changes.
- Helps customers keep their account information up to date.
- Restricts access to authenticated users.

<details>
<summary>Edit Account Details Page</summary>

![Edit Account Details](home/static/images/edit-account-details.png)

</details>

### Sign Out

The Sign Out page allows customers to securely log out of their trade accounts.

- Displays a confirmation message before signing out.
- Prevents accidental sign-outs by requiring confirmation.
- Ends the customer's authenticated session.
- Helps protect account information when using shared devices.

<details>
<summary>Sign Out Page</summary>

![Sign Out](home/static/images/sign-out.png)

</details>

### Why Us

The Why Us page introduces the business and explains the benefits of choosing Case & Connect Wholesalers.

- Displays a clear, centred page heading.
- Highlights reliable products, simple ordering and helpful support.
- Includes an Open a Trade Account call-to-action button.
- Maintains a consistent colour scheme and responsive layout.

<details>
<summary>Why Us Page</summary>

![Why Us Page](home/static/images/why-us.png)

</details>

### Footer

The footer provides customers with quick access to useful links and business information.

- Displays the business name and tagline.
- Includes social media icons for Instagram, Facebook and LinkedIn.
- Provides contact information.
- Includes quick links to Shop All and Why Us.
- Displays account links depending on whether the customer is logged in or logged out.
- Displays copyright information.
- Maintains a consistent design throughout the website.

<details>
<summary>Footer - Logged In</summary>

![Footer Logged In](home/static/images/footer-logged-in.png)

</details>

<details>
<summary>Footer - Logged Out</summary>

![Footer Logged Out](home/static/images/footer-logged-out.png)

</details>

### Future Features

Although the website provides the core functionality required for a wholesale e-commerce platform, the following features could be implemented in future development:

- Individual Order Details - Allow customers to view a detailed breakdown of previous orders.
- Order Tracking - Allow customers to track the progress of their orders.
- Wishlist - Allow customers to save products for future purchases.
- Bulk Discounts - Offer discounted prices based on the quantity ordered.
- Low Stock Notifications - Notify customers when products are back in stock.
- Customer Reviews - Allow customers to leave product ratings and reviews.
- Contact Form - Allow customers to submit enquiries directly through the website.
- Downloadable Invoices - Allow customers to download invoices for their business records.

## Database Design

The database uses Django's Object-Relational Mapping (ORM) to manage data and relationships between models.

### Models

#### Category Model

The Category model organises products into categories, allowing customers to browse and filter products.

| Field | Field Type | Description |
| --- | --- | --- |
| id | Primary Key | Unique category identifier |
| name | CharField | Category name (maximum 100 characters) |

#### Product Model

The Product model stores product information, pricing, stock levels and images.

| Field | Field Type | Description |
| --- | --- | --- |
| id | Primary Key | Unique product identifier |
| name | CharField | Product name (maximum 200 characters) |
| description | TextField | Product description |
| price | DecimalField | Product price with two decimal places |
| stock | PositiveIntegerField | Available stock, defaulting to 0 |
| category | ForeignKey | Optional relationship to the Category model |
| image | ImageField | Optional product image |

#### Order Model

The Order model stores customer contact details, delivery
information, order totals and payment status.

| Field | Field Type | Description |
| --- | --- | --- |
| id | Primary Key | Unique order identifier |
| user | ForeignKey | Optional relationship to the User model |
| full_name | CharField | Customer's full name |
| email | EmailField | Customer's email address |
| phone_number | CharField | Customer's contact number |
| address_line_1 | CharField | Primary delivery address |
| address_line_2 | CharField | Optional additional address |
| town_or_city | CharField | Delivery town or city |
| postcode | CharField | Delivery postcode |
| country | CharField | Delivery country |
| date | DateTimeField | Automatically recorded order creation date |
| order_total | DecimalField | Total cost of the order |
| payment_status | BooleanField | Indicates whether payment is confirmed |
| stock_issue | BooleanField | Indicates whether a stock issue occurred |
| stripe_payment_intent_id | CharField | Unique Stripe payment intent identifier, when provided |

#### CustomerProfile Model

The CustomerProfile model stores additional customer
contact and delivery information associated with a
registered user account.

| Field | Field Type | Description |
| --- | --- | --- |
| id | Primary Key | Unique customer profile identifier |
| user | OneToOneField | Relationship to the User model |
| phone_number | CharField | Customer's contact number |
| address_line_1 | CharField | Primary delivery address |
| address_line_2 | CharField | Additional delivery address |
| town_or_city | CharField | Delivery town or city |
| postcode | CharField | Delivery postcode |
| country | CharField | Delivery country |

#### User Model

The User model is provided by Django's built-in
authentication system and manages user accounts,
authentication and access permissions.

| Field | Field Type | Description |
| --- | --- | --- |
| id | Primary Key | Unique user identifier |
| username | CharField | Unique username |
| first_name | CharField | User's first name |
| last_name | CharField | User's last name |
| email | EmailField | User's email address |
| password | CharField | Securely hashed password |
| is_active | BooleanField | Indicates whether the account is active |
| is_staff | BooleanField | Controls access to the admin site |
| is_superuser | BooleanField | Grants all permissions |
| date_joined | DateTimeField | Account creation date |
| last_login | DateTimeField | Most recent login date |

### Entity Relationship Diagram (ERD)

The Entity Relationship Diagram illustrates the structure of the database and the relationships between the six main models. It demonstrates how customer accounts, products, categories and orders are connected through primary and foreign keys.

The diagram was created using dbdiagram.io.

![Entity Relationship Diagram](home/static/images/database-erd.png)

## Technologies Used

### Languages

- **HTML5** - Used to structure the website and its content.
- **CSS3** - Used to style the website and create responsive layouts.
- **JavaScript** - Used to provide interactive functionality and support the Stripe payment process.
- **Python** - Used to develop the backend functionality, manage database operations and process customer orders.

### Frameworks and Libraries

- **Django** - Used as the main web framework to develop the backend functionality, manage database models, views and URL routing.
- **Django Cloudinary Storage** - Used to integrate Cloudinary media storage with Django.
- **Bootstrap 5** - Used to create responsive layouts, navigation, forms, buttons and product cards.
- **Django Allauth** - Used to manage user registration, authentication and sign-out functionality.
- **Font Awesome** - Used to provide icons throughout the website.
- **Stripe** - Used to integrate payment processing and handle payment confirmations in test mode.
- **Django Storages** - Used to support external file storage.
- **Cloudinary** - Used to store and deliver product images on the deployed website.
- **Gunicorn** - Used as the production web server for the deployed application.
- **WhiteNoise** - Used to serve static files in the production environment.
- **Pillow** - Used to support image handling in Django.
- **Psycopg** - Used to connect Django to the PostgreSQL database.
- **dj-database-url** - Used to configure the database connection through an environment variable.

### Databases

- **SQLite** - Used as the local database during development and testing.
- **PostgreSQL** - Used as the production database on Heroku to store products, customer accounts, orders and order details.

### Stripe 

- **Stripe API** – Used to process secure online payments during checkout.
- **Stripe Payment Element** – Used to display the payment form and collect payment details securely.
- **Stripe Webhooks** – Used to notify the Django application when a payment succeeds and update the order's payment status.
- **Stripe CLI** – Used during local development to test and forward webhook events to the Django application.


### Tools and Platforms

- **Visual Studio Code** - Used to write, edit and manage the project code.
- **Git** - Used for version control throughout development.
- **GitHub** - Used to store the project repository, track changes and manage user stories through GitHub Issues.
- **Heroku** - Used to deploy and host the live website.
- **Figma** - Used to create desktop, tablet and mobile wireframes.
- **dbdiagram.io** - Used to create the Entity Relationship Diagram (ERD).
- **Stripe Dashboard** - Used to monitor and verify test payments.
- **Stripe CLI** - Used to test webhook events during local development.
- **Chrome Developer Tools** - Used to inspect, debug and test responsive layouts.
- **Lighthouse** - Used to assess performance, accessibility, best practices and SEO.
- **WAVE** - Used to evaluate website accessibility.
- **W3C Validators** - Used to validate HTML and CSS.
- **Adobe Firefly** - Used to generate images for the website.
- **Icons 8** - Used for logo and favicon.
- **TinyPNG** - Used to convert images to WebP format and optimise image file sizes to improve website performance.
- **Coolors** - Used to check colour contrast ratios and support accessible colour choices throughout the website.

## Testing

### W3C HTML Validation

The W3C HTML Validator was used to check the rendered HTML for errors and ensure compliance with HTML standards.

#### Home Page

Initial validation identified two errors caused by a missing closing `</div>` tag in the category section. After correcting the issue, the page was retested locally and passed with no errors.

<details>
<summary>Home Page - Before Fix</summary>

![HTML validation before fix](home/static/images/html-validation-home-before.png)

</details>

<details>
<summary>Home Page - After Fix</summary>

![HTML validation after fix](home/static/images/html-validation-home-after.png)

</details>

#### Shop All Page

The Shop All page was validated with no errors. No corrections were required.

<details>
<summary>Shop All HTML Validation</summary>

![Shop All HTML validation](home/static/images/html-validation-shop-all.png)

</details>

#### Product Details Page

The Product Details page was validated with no errors. No corrections were required.

<details>
<summary>Product Details HTML Validation</summary>

![Product Details HTML validation](home/static/images/html-validation-product-details.png)

</details>

#### Shopping Bag Page

The Shopping Bag page was validated with products in the bag and passed with no errors. No corrections were required.

<details>
<summary>Shopping Bag HTML Validation</summary>

![Shopping Bag HTML validation](home/static/images/html-validation-shopping-bag.png)

</details>

#### Empty Shopping Bag

The Shopping Bag page was also validated in its empty state to ensure the alternative content contained no HTML errors. No corrections were required.

<details>
<summary>Empty Shopping Bag HTML Validation</summary>

![Empty Shopping Bag HTML validation](home/static/images/html-validation-empty-bag.png)

</details>

#### Checkout Page

Initial validation identified a warning due to the absence of an h1 heading. The Checkout title was changed from a span element to an h1 heading.

Further validation identified a skipped heading level between h1 and h3. The heading hierarchy was corrected while retaining the existing visual styling.

The page was retested and passed with no errors.

<details>
<summary>Checkout HTML Validation - Initial Warning</summary>

![Initial warning](home/static/images/html-validation-checkout-before.png)

</details>

<details>
<summary>Checkout HTML Validation - Heading Hierarchy Error</summary>

![Heading hierarchy error](home/static/images/html-validation-checkout-before2.png)

</details>

<details>
<summary>Checkout HTML Validation - After Fixes</summary>

![Successful validation](home/static/images/html-validation-checkout-after.png)

</details>

#### Order Confirmation Page

The Order Confirmation page was validated following a successful test payment and passed with no errors. No corrections were required.

<details>
<summary>Order Confirmation HTML Validation</summary>

![Order Confirmation HTML validation](home/static/images/html-validation-order-confirmation.png)

</details>

#### My Account Page

Initial validation identified two HTML errors caused by a missing closing div tag in the My Account page container.

The missing closing tag was added before the Django endblock tag. The page was retested and passed with no errors.

<details>
<summary>My Account HTML Validation - Before Fix</summary>

![My Account validation before fix](home/static/images/html-validation-my-account-before.png)

</details>

<details>
<summary>My Account HTML Validation - After Fix</summary>

![My Account validation after fix](home/static/images/html-validation-my-account-after.png)

</details>

#### Edit Account Details Page

The Edit Account Details page was validated with no errors. No corrections were required.

<details>
<summary>Edit Account Details HTML Validation</summary>

![Edit Account Details HTML validation](home/static/images/html-validation-edit-details.png)

</details>

#### Login Page

The Login page was validated with no errors. No corrections were required.

<details>
<summary>Login HTML Validation</summary>

![Login HTML validation](home/static/images/html-validation-login.png)

</details>

#### Registration Page

Initial validation identified four HTML errors and one heading hierarchy warning.

The main heading was changed from h2 to h1, and the Django form rendering was changed from form.as_p to form.as_div to correct the invalid HTML structure.

CSS styling was updated to restore the spacing between form fields. The password requirements were retained above the password input to improve usability.

The page was retested and passed with no HTML errors. A new test account was successfully registered to confirm that the registration functionality remained operational.

<details>
<summary>Registration HTML Validation - Before Fixes</summary>

![Registration validation before fixes](home/static/images/html-validation-registration-before.png)

</details>

<details>
<summary>Registration HTML Validation - After Fixes</summary>

![Registration validation after fixes](home/static/images/html-validation-registration-after.png)

</details>

#### Sign Out Page

The initial HTML validation identified a warning due to
the absence of an h1 heading. The heading was changed
from h2 to h1 while retaining the original appearance
using Bootstrap styling.

The page was revalidated successfully.

<details>
<summary>Validation Logout Before Fix</summary>

![Sign Out Before](home/static/images/html-validation-logout-before.png)

</details>

<details>
<summary>Validation Logout After Fix</summary>

![Sign Out After](home/static/images/html-validation-logout-after.png)

</details>

#### Why Us Page

The Why Us page was validated using the W3C HTML
Validator, with no errors identified.

<details>
<summary>HTML Validation Why-Us Results</summary>

![Why Us HTML Validation](home/static/images/html-validation-why-us.png)

</details>

### W3C CSS Validation

The custom style.css file was validated using the
W3C CSS Validation Service.

The stylesheet successfully passed CSS Level 3
validation with no errors. No corrections were required.

<details>
<summary>CSS Validation Results</summary>

![CSS Validation](home/static/images/css-validation.png)

</details>

### JavaScript Validation

The custom JavaScript embedded within the HTML templates
was validated using JSHint.

During validation, warnings were identified relating to
ECMAScript compatibility and the formatting of conditional
expressions. These were resolved by updating the JSHint
configuration and correcting the code formatting.

The external Stripe variable was also declared within
JSHint to recognise the Stripe JavaScript library.

### JavaScript Validation Results

| Page | Functionality | Result |
| --- | --- | --- |
| Login | Password visibility toggle | Pass |
| Registration | Password visibility toggle | Pass |
| Checkout | Stripe payment functionality | Pass |

<details>
<summary>Login JavaScript Validation - Before and After</summary>

**Before Fixes**

![Login JavaScript Before](home/static/images/js-validation-login-before.png)

**After Fixes**

![Login JavaScript After](home/static/images/js-validation-login-after.png)

</details>

<details>
<summary>Registration JavaScript Validation - Before and After</summary>

**Before Fixes**

![Registration JavaScript Before](home/static/images/js-validation-registration-before.png)

**After Fixes**

![Registration JavaScript After](home/static/images/js-validation-registration-after.png)

</details>

<details>
<summary>Checkout JavaScript Validation</summary>

![Checkout JavaScript Validation](home/static/images/js-validation-checkout.png)

</details>

### Python Validation

The Python code was validated using pycodestyle to check compliance with PEP 8 coding standards.

During validation, several formatting issues were identified and corrected, including:

- Incorrect indentation.
- Trailing whitespace.
- Excessive blank lines.
- Missing newlines at the end of files.
- Lines exceeding the 79-character limit.

Following these corrections, all four Django apps were validated again with no issues reported. Automatically generated migration files and cache directories were excluded from validation.

| Django App | Validation Result |
| --- | --- |
| Home | Pass |
| Products | Pass |
| Bag | Pass |
| Checkout | Pass |

All 10 automated Django tests were rerun following the corrections and passed successfully.

<details>
<summary>Home App Python Validation</summary>

![Home Validation](home/static/images/python-validation-home.png)

</details>

<details>
<summary>Products App - Before and After</summary>

**Before Fixes**

![Products Before](home/static/images/python-validation-products-before.png)

**After Fixes**

![Products After](home/static/images/python-validation-products-after.png)

</details>

<details>
<summary>Shopping Bag App - Before and After</summary>

**Before Fixes**

![Bag Before](home/static/images/python-validation-bag-before.png)

**After Fixes**

![Bag After](home/static/images/python-validation-bag-after.png)

</details>

<details>
<summary>Checkout App - Before Fixes</summary>

![Checkout Before](home/static/images/python-validation-checkout-before.png)

**After Fixes**

![Checkout Before](home/static/images/python-validation-checkout-after.png)

</details>

<details>
<summary>Combined Python Validation - Final Results</summary>

![Final Python Validation](home/static/images/python-validation-after.png)

</details>

### WAVE Accessibility Testing

The WAVE Web Accessibility Evaluation Tool was used
to assess the accessibility of 12 pages across the
Case & Connect Wholesalers website.

Testing included colour contrast, heading structure,
alternative text, form labels and ARIA attributes.

All 12 pages achieved an AIM score of 10/10, with
no detected accessibility or contrast errors.

#### WAVE Testing Results

| Page | Errors | Contrast Errors | Alerts | AIM Score |
| --- | --- | --- | --- | --- |
| Home | 0 | 0 | 1 | 10/10 |
| Shop All | 0 | 0 | 1 | 10/10 |
| Product Details | 0 | 0 | 2 | 10/10 |
| Shopping Bag | 0 | 0 | 2 | 10/10 |
| Checkout | 0 | 0 | 1 | 10/10 |
| Order Confirmation | 0 | 0 | 1 | 10/10 |
| My Account | 0 | 0 | 1 | 10/10 |
| Edit Account Details | 0 | 0 | 1 | 10/10 |
| Login | 0 | 0 | 1 | 10/10 |
| Registration | 0 | 0 | 1 | 10/10 |
| Sign Out | 0 | 0 | 1 | 10/10 |
| Why Us | 0 | 0 | 1 | 10/10 |

#### WAVE Alerts and Improvements

During initial testing, WAVE identified a possible
heading alert in the footer. The heading markup was
updated, and subsequent testing confirmed that
the alert was resolved.

The remaining redundant link alerts relate to the
website logo and Home navigation link directing
users to the same page.

Possible heading alerts were also identified for
the product price and shopping bag total.

These alerts require manual review. Automated
testing alone does not guarantee full accessibility
compliance.

#### WAVE Testing Evidence

<details>
<summary>Home Page</summary>

**Before**

![WAVE Home](home/static/images/wave-home-before.png)

**After**

![WAVE Home](home/static/images/wave-home-after.png)

</details>

<details>
<summary>Shop All</summary>

![WAVE Shop All](home/static/images/wave-shop-all.png)

</details>

<details>
<summary>Product Details</summary>

![WAVE Product Details](home/static/images/wave-product-details.png)

</details>

<details>
<summary>Shopping Bag</summary>

![WAVE Shopping Bag](home/static/images/wave-shopping-bag.png)

</details>

<details>
<summary>Checkout</summary>

![WAVE Checkout](home/static/images/wave-checkout.png)

</details>

<details>
<summary>Order Confirmation</summary>

![WAVE Order Confirmation](home/static/images/wave-order-confirmation.png)

</details>

<details>
<summary>My Account</summary>

![WAVE My Account](home/static/images/wave-my-account.png)

</details>

<details>
<summary>Edit Account Details</summary>

![WAVE Edit Details](home/static/images/wave-edit-details.png)

</details>

<details>
<summary>Login</summary>

![WAVE Login](home/static/images/wave-login.png)

</details>

<details>
<summary>Registration</summary>

![WAVE Registration](home/static/images/wave-registration.png)

</details>

<details>
<summary>Sign Out</summary>

![WAVE Sign Out](home/static/images/wave-sign-out.png)

</details>

<details>
<summary>Why Us</summary>

![WAVE Why Us](home/static/images/wave-why-us.png)

</details>


### Lighthouse Testing

Lighthouse testing was carried out using Google Chrome DevTools throughout the development of Case & Connect Wholesalers to assess the website's performance, accessibility, best practices and SEO.

Testing was conducted on both mobile and desktop to evaluate the user experience across different screen sizes. Issues identified during testing were investigated and improvements were made where possible. Further testing was carried out to assess the effectiveness of these changes.

The results are documented in the tables below, along with available screenshots as supporting evidence.

#### Mobile Lighthouse Testing

| Page | Performance | Accessibility | Best Practices | SEO |
|---|---:|---:|---:|---:|
| Home | 94 | 100 | 77 | 91 |
| Shop All | 93 | 100 | 77 | 91 |
| Product Details | 98 | 98 | 77 | 91 |
| Shopping Bag | 100 | 100 | 77 | 100 |
| Checkout | 96 | 94 | 73 | 91 |
| Order Confirmation | 98 | 100 | 100 | 100 |
| My Account | 98 | 95 | 100 | 91 |
| Edit Account Details | 98 | 100 | 100 | 100 |
| Login | 98 | 94 | 100 | 91 |
| Registration | 98 | 94 | 100 | 91 |
| Sign Out | 98 | 100 | 100 | 91 |
| Why Us | 98 | 98 | 100 | 91 |

##### Mobile Lighthouse Evidence

The following screenshots provide supporting evidence of Lighthouse testing carried out throughout development. Where improvements were made, available screenshots demonstrate the results before and after changes.

<details>
<summary>Home Page</summary>

![Mobile Home Lighthouse](home/static/images/lighthouse-mobile-home.png)

</details>

<details>
<summary>Home Page - Updated</summary>

![Mobile Home Updated](home/static/images/mobile-updated-home-test.png)

</details>

<details>
<summary>Products Page</summary>

![Mobile Products Lighthouse](home/static/images/mobile-lighthouse-products.png)

</details>

<details>
<summary>Why Us Page</summary>

![Mobile Why Us Lighthouse](home/static/images/mobile-lighthouse-whyus.png)

</details>

<details>
<summary>Shopping Bag</summary>

![Mobile Shopping Bag](home/static/images/mobile-bag.png)

</details>

<details>
<summary>Shopping Bag - Updated</summary>

![Mobile Shopping Bag Updated](home/static/images/mobile-bag-updated.png)

</details>

<details>
<summary>Login Page</summary>

![Mobile Login](home/static/images/mobile-account-login.png)

</details>

<details>
<summary>Registration Page</summary>

![Mobile Registration](home/static/images/mobile-account-signup.png)

</details>

<details>
<summary>My Account</summary>

![Mobile My Account](home/static/images/mobile-myaccount.png)

</details>

<details>
<summary>Sign Out Page</summary>

![Mobile Sign Out](home/static/images/mobile-myaccount-logout.png)

</details>

#### Desktop Lighthouse Testing

| Page | Performance | Accessibility | Best Practices | SEO |
|---|---:|---:|---:|---:|
| Home | 100 | 100 | 77 | 100 |
| Shop All | 100 | 100 | 77 | 100 |
| Product Details | 100 | 100 | 77 | 100 |
| Shopping Bag | 100 | 100 | 77 | 100 |
| Checkout | 99 | 100 | 77 | 100 |
| Order Confirmation | 100 | 100 | 100 | 100 |
| My Account | 100 | 100 | 100 | 100 |
| Edit Account Details | 100 | 100 | 100 | 100 |
| Login | 100 | 100 | 100 | 100 |
| Registration | 100 | 100 | 100 | 100 |
| Sign Out | 100 | 100 | 100 | 100 |
| Why Us | 100 | 100 | 100 | 100 |

##### Desktop Lighthouse Evidence

<details>
<summary>Login Page</summary>

![Desktop Login](home/static/images/desktop-accounts-login.png)

</details>

<details>
<summary>Login Page - Updated</summary>

![Desktop Login Updated](home/static/images/desktop-accounts-login-updated.png)

</details>

<details>
<summary>Sign Out Page</summary>

![Desktop Sign Out](home/static/images/desktop-accounts-logout.png)

</details>

<details>
<summary>My Account</summary>

![Desktop My Account](home/static/images/desktop-myaccount.png)

</details>

<details>
<summary>My Account - Updated</summary>

![Desktop My Account Updated](home/static/images/desktop-myaccount-updated.png)

</details>

<details>
<summary>Order Confirmation</summary>

![Desktop Order Confirmation](home/static/images/desktop-success-payment.png)

</details>

#### Lighthouse Issues and Fixes

| Page | Device Tested | Issue Identified | Fix Implemented | Result |
|---|---|---|---|---|
| Home | Mobile | Missing main landmark | Added a main HTML element | Improved accessibility |
| Home | Mobile | Incorrect footer heading structure | Corrected footer heading hierarchy | Accessibility improved from 96 to 100 following both fixes |
| Shopping Bag | Mobile | Incorrect heading hierarchy | Changed h3 to h2 while retaining Bootstrap styling | Accessibility improved to 100 |
| Shopping Bag | Mobile and Desktop | Excessive spacing within product cards | Adjusted CSS styling and spacing | Improved responsive layout |
| Checkout | Mobile and Desktop | Missing form label associations | Added matching label attributes using Django's id_for_label | Desktop accessibility improved to 100 |
| My Account | Desktop | Insufficient colour contrast on Logout link | Changed the link to a darker text colour | Accessibility improved from 95 to 100 |
| Login | Desktop | Password visibility button missing an accessible name | Added an aria-label attribute | Accessibility improved from 94 to 100 |
| Why Us | Desktop | Incorrect heading hierarchy | Changed card headings from h3 to h2 while retaining Bootstrap styling | Accessibility improved from 98 to 100 |

All accessibility improvements were implemented across the website, benefiting both mobile and desktop users. Pages were retested following the changes to assess the effectiveness of the improvements.

During Lighthouse testing, some pages received a Best Practices score of 77. Third-party cookie warnings associated with Cloudinary were identified during the investigation. These warnings have been documented as a known limitation of the current implementation.

### Manual Testing

#### Shopping Bag Functionality Testing

Initial shopping bag functionality testing was carried out before the minimum wholesale order quantity of 10 units per product was introduced. These results have been retained to demonstrate testing throughout the development process.

Test |	Expected Result |	Actual Result |	Status |
|---|---|---|---|
|Add product to bag |	Product appears in shopping bag |	Product added successfully |	Pass |
|Remove product |	Product disappears and total updates |	Product removed successfully |	Pass |
|Increase quantity from 1 to 3 |	Subtotal and total recalculate |	Both updated to £26.97 | Pass |
|Decrease quantity from 3 to 2 |	Subtotal and total recalculate |	Both updated to £17.98 | Pass |
|Enter quantity of 0 |	Browser prevents submission	| Validation warning displayed |	Pass |
|Enter quantity above stock | Browser prevents submission | Validation warning displayed | Pass |

##### Updated Wholesale Quantity Testing

Following the introduction of the minimum wholesale order quantity of 10 units per product, additional manual testing was carried out using the Colourful Phone Grip, priced at £5.99 per unit.

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Add 10 units to bag | Product added with correct quantity and total | Quantity 10, total £59.90 | Pass |
| Increase quantity from 10 to 20 | Subtotal and total recalculate | Total updated to £119.80 | Pass |
| Decrease quantity from 20 to 10 | Subtotal and total recalculate | Total returned to £59.90 | Pass |
| Enter quantity of 9 | Browser prevents submission | Minimum quantity validation warning displayed | Pass |
| Enter quantity above available stock | Browser prevents submission | Maximum stock validation warning displayed | Pass |
| Remove product | Shopping bag becomes empty | Product removed and bag cleared | Pass |

<details>
<summary>Minimum Quantity Validation</summary>

![Minimum Quantity Validation](home/static/images/minimum-quantity-validation.png)

</details>

<details>
<summary>Maximum Stock Validation</summary>

![Maximum Stock Validation](home/static/images/maximum-stock-validation.png)

</details>

All six manual tests passed, confirming that shopping bag quantity updates, total calculations, browser quantity validation and product removal worked as expected.

#### Stripe Payment Testing

Stripe was integrated into the checkout system to allow customers to make secure payments. Testing was carried out locally using Stripe's test environment and Stripe CLI to check that payments were processed correctly.

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Successful Stripe payment | Payment completes successfully | Payment completed and confirmation page displayed | Pass |
| Payment status update | Order marked as paid after successful payment | Payment status checkbox ticked in Django Admin | Pass |
| Duplicate order prevention | Repeated checkout submissions do not create additional orders | Order count remained at 8 after repeated submissions | Pass |
| Shopping bag after payment | Shopping bag clears after successful payment | Shopping bag was empty | Pass |
| New order after payment | A new checkout creates a separate order | Order count increased from 8 to 9 | Pass |
| Unpaid order status | New order remains unpaid until payment succeeds | Order 9 payment status remained unticked | Pass |
| Repeat checkout submission |	Existing pending order is reused |	Order count remained at 12 | Pass |
| Refresh payment confirmation |	No duplicate order created | Order count remained at 12 | Pass|
| Customer order history|	Paid order displays with product details|	Order #12 displayed Black USB Hubs, quantity 1, £15.99|	Pass|

**Test Results:** All 9 manual Stripe payment tests passed successfully in the local development environment.

### Stock Management Testing

Additional manual testing was carried out in both the local development environment and the deployed Heroku application to verify that stock quantities were updated correctly following successful payments.

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Local stock reduction | Stock decreases by the purchased quantity | Stock reduced correctly by 10 units following successful payments | Pass |
| Live stock reduction | Stock decreases from 100 to 90 after purchasing 10 units | Stock successfully reduced to 90 | Pass |
| Refresh order confirmation | Stock is not deducted again | Stock remained at 90 | Pass |
| Reprocess an already-paid order | Stock remains unchanged | Order 31 returned True and stock remained at 10 | Pass |

**Test Results:** All four stock management tests passed successfully. Duplicate payment processing was tested directly through the Django shell using the `confirm_order_payment()` function.

#### Checkout Bag Changes Testing

Additional manual testing was carried out to verify that changes to the shopping bag were reflected in the final order.

During testing, checkout was started without completing payment. The shopping bag was then updated with additional products before returning to checkout.

The checkout process was updated to refresh the existing unpaid order's line items and total to match the current shopping bag.

**Result:** Pass — Order #15 was completed successfully with all three products displayed in the customer's order history. The order total was £27.97, matching the checkout summary.

#### My Account Manual Testing

Manual testing was carried out to verify that customers could view their account information and completed orders.

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Access My Account | Account page displays for logged-in users | Account page displayed successfully | Pass |
| View completed orders | Paid orders appear in order history | Completed orders displayed successfully | Pass |
| View order details | Product names, quantities and prices are displayed | Order #15 displayed all three purchased products | Pass |
| Check order total | Total matches the completed checkout | Order #15 displayed the correct total of £27.97 | Pass |
| Order history sorting | Most recent orders appear first | Order #15 appeared above previous orders | Pass |

**Test Results:** All five manual My Account tests passed successfully.

#### Custom 404 Error Page Testing

A custom 404 error page was created to provide users with a clear message and a link back to the homepage when an invalid URL is accessed.

Local testing was carried out using Django's test client without modifying the project's security settings.

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Access an invalid URL | HTTP 404 response | 404 returned | Pass |
| Custom template rendering | Custom error page content returned | Content verified | Pass |

**Live Website Testing:** The custom 404 error page was successfully tested on the deployed Heroku website. The error message, navigation and footer displayed correctly, and the Return to Homepage button successfully redirected the user to the homepage.

**Result:** Pass

<details>
<summary>Custom 404 Error Page Evidence</summary>

![Custom 404 Error Page](home/static/images/404-page.png)

</details>


### Automated Testing

Automated testing was carried out using Django's built-in `TestCase` framework to verify the functionality of the shopping bag.

The tests are located in `bag/tests.py`.

Following the introduction of the minimum wholesale order quantity of 10 units per product, the shopping bag automated tests were updated to reflect the new quantity requirements. All six shopping bag tests passed successfully after these changes.

To run the tests, the following command was used:

```bash
python manage.py test bag
```

#### Shopping Bag Automated Tests

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Update product quantity | Quantity updates from 10 to 20 | Quantity successfully updated to 20 | Pass |
| Reject zero quantity | Original quantity remains unchanged | Quantity remained at 10 | Pass |
| Reject quantity exceeding stock | Quantity of 51 rejected when stock is 50 | Quantity remained at 10 | Pass |
| Add product to bag | Product added with minimum quantity of 10 | Product successfully added with quantity of 10 | Pass |
| Remove product from bag | Product removed from session | Product successfully removed | Pass |
| Calculate shopping bag total | 10 units at £5.99 produce £59.90 | Subtotal and total both £59.90 | Pass |

**Test Results:** All six automated tests passed successfully.

Django's test framework created a separate test database, allowing the tests to run without modifying the development database.

#### Checkout Automated Tests

Automated testing was carried out using Django's built-in `TestCase` framework to check the checkout page, form validation and order line item calculations.

The tests are located in `checkout/tests.py`.

To run the tests, the following command was used:

```bash
python manage.py test checkout
```

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Checkout page loads | Page returns HTTP 200 | Page loaded successfully | Pass |
| Valid checkout form | Form accepts valid customer details | Form validated successfully | Pass |
| Missing email address | Form rejects missing required email | Validation error detected | Pass |
| Order line item total | 10 units at £5.99 total £59.90 | Correct total of £59.90 calculated | Pass |

**Test Results:** All 4 checkout automated tests passed successfully. All 10 automated tests across the project passed.

### Live Website Testing

After deploying Case & Connect Wholesalers to Heroku, I carried out additional testing to ensure the shopping bag and checkout functionality worked correctly on the live website.

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Add a product to the bag | Shopping bag counter displays 1 | Counter displayed 1 | Pass |
| Add another product | Shopping bag counter increases to 2 | Counter displayed 2 | Pass |
| Remove a product | Shopping bag counter decreases | Counter decreased correctly | Pass |
| Empty the shopping bag | Shopping bag counter disappears | Counter disappeared | Pass |
| Complete Stripe test checkout | Payment succeeds and shopping bag clears | Test payment succeeded and counter disappeared | Pass |

**Outcome:** The shopping bag counter and Stripe test checkout worked as expected on the deployed Heroku website.

#### Live Product and Image Testing

After importing 24 additional products into the Heroku PostgreSQL database, I carried out manual testing to confirm that the products and their images displayed correctly on the deployed website.

| Test | Expected Result | Actual Result | Status |
| --- | --- | --- | --- |
| Check live Django admin | All 37 products are available | All 37 products appeared | Pass |
| Check Shop All page | All imported products are displayed | All 37 products were available | Pass |
| Check product images | Product images load correctly | All new product images displayed successfully | Pass |
| Check original products | Existing products remain available | Original 13 products remained available | Pass |
| Check White USB Hub image | Image loads from Cloudinary | Image displayed successfully | Pass |

**Test Results:** All five manual product and image tests passed successfully on the deployed Heroku website.

#### Live Checkout and Order Testing

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Display order confirmation number | Order number appears after successful payment | Order #69 displayed on confirmation page | Pass |
| Clear shopping bag after payment | Shopping bag becomes empty after successful payment | Shopping bag was empty after order #69 | Pass |
| Save completed order | Completed order appears in customer's Recent Orders | Order #69 appeared in Recent Orders | Pass |
| Check for duplicate orders | Completed order appears only once | Order #69 appeared only once | Pass |
| Refresh Recent Orders | Refreshing My Account does not create another order | Order #69 remained visible only once | Pass |

**Test Results:** All five live checkout and order tests passed successfully. Order #69 was confirmed, the shopping bag cleared, and no duplicate order was observed during testing.


### User Feedback Testing

User feedback testing was carried out by a family member who tested the website from account registration through to completing a successful test purchase. The feedback helped identify usability improvements and confirm that key purchasing features were functioning correctly.

#### Feedback and Improvements

| Feedback Received | Action Taken | Retesting Result |
|---|---|---|
| Email address appeared to become the username automatically | Registration was retested using separate email and username values. Browser autofill was identified as a possible cause. | Registration successful using a different username. |
| Unable to view the password when registering | Password visibility eye icons were added inside both password fields. | Pass |
| Create Account button appeared unresponsive | Registration was attempted again successfully. The original cause could not be confirmed. | Pass |

#### Positive User Feedback

| Feature Tested | Feedback Received | Result |
|---|---|---|
| Duplicate email registration | Registration using an existing email address was prevented. | Pass |
| Product search | Products could be searched successfully. | Pass |
| Product details | Product descriptions were clear and informative. | Pass |
| Add to bag | Products were successfully added to the shopping bag. | Pass |
| Bag calculations | Order totals were calculated automatically. | Pass |
| Remove products | Products could be removed from the bag. | Pass |
| Shopping bag navigation | The shopping bag and its contents were accessible. | Pass |
| Checkout form | Customer and billing details could be entered successfully. | Pass |
| Payment process | The user could proceed to payment and enter test card details. | Pass |
| Stripe payment | Test payment was completed successfully. | Pass |
| Wholesale quantities | Product quantities could be adjusted while respecting the minimum order quantity of 10 units. | Pass |

The feedback was valuable in identifying improvements to the registration experience, particularly the addition of password visibility controls. Subsequent testing confirmed that the registration and purchasing processes were functioning as expected.

#### Mentor Feedback and Improvements

During a mentor review, feedback was provided on the website's functionality and purchasing process. This feedback helped identify areas requiring clarification and further development.

| Mentor Feedback | Action Taken | Retesting Result |
|---|---|---|
| Open a Trade Account button appeared unresponsive | Clarified that the mentor was already logged into an existing account. | Behaviour explained and acknowledged by mentor. |
| Add to Order button on the homepage was not working | Corrected the functionality to allow products to be added directly to the shopping bag. | Pass - Products successfully added to the bag. |
| Available stock quantities remained unchanged after a purchase | Implemented stock management functionality to automatically reduce available stock following successful payment. | Pass - Stock quantities decreased correctly after successful purchases. |

The mentor's feedback contributed to improvements in the purchasing process and stock management functionality. Further testing was carried out to confirm that the implemented changes worked as expected.

### Responsive Testing

Responsive testing was carried out throughout the development process to ensure that the website was accessible, functional and visually consistent across mobile, tablet and desktop screen sizes.

Chrome DevTools was used to simulate different screen sizes and identify layout, navigation and usability issues. Adjustments were made where necessary to improve the user experience across different devices.

#### Mobile Testing

| Page Tested | Expected Result | Status |
|---|---|---|
| Home | Hero section, navigation and product cards display correctly | Pass |
| Shop All | Product cards, category filters and search fit the screen | Pass |
| Product Details | Product images, descriptions and quantity controls display correctly | Pass |
| Shopping Bag | Product information, quantity controls and totals remain accessible | Pass |
| Checkout | Customer details and payment fields fit the screen | Pass |
| Order Confirmation | Order information displays clearly | Pass |
| My Account | Customer information and order history remain readable | Pass |
| Edit Account Details | Form fields and buttons display correctly | Pass |
| Login | Login form fits the screen | Pass |
| Registration | Registration form fits the screen | Pass |
| Sign Out | Confirmation message and buttons display correctly | Pass |
| Why Us | Information cards, text, call-to-action button and footer display correctly | Pass |

<details>
<summary>Mobile Responsive Testing Evidence</summary>

![Mobile Responsive Testing](home/static/images/responsive-mobile-why-us.png)

</details>

#### Tablet Testing

Tablet responsive testing was carried out using Chrome DevTools at a viewport size of 768 x 768 pixels.

| Page Tested | Expected Result | Status |
|---|---|---|
| Home | Hero section, navigation and product cards display correctly | Pass |
| Shop All | Two-column product grid, category filters and search display correctly | Pass |
| Product Details | Product image, description and quantity controls fit the screen | Pass |
| Shopping Bag | Product information, quantity controls, totals and buttons display correctly | Pass |
| Checkout | Contact details, delivery fields, payment section and order summary fit the screen | Pass |
| Order Confirmation | Order information remains clear and readable | Pass |
| My Account | Customer details and order history display correctly | Pass |
| Edit Account Details | Form fields and buttons fit the screen | Pass |
| Login | Login form and password visibility control display correctly | Pass |
| Registration | Registration fields and password visibility controls display correctly | Pass |
| Sign Out | Confirmation message and buttons display correctly | Pass |
| Why Us | Three-column information cards, text, button and footer display correctly | Pass |

All tablet layout checks passed, with no additional layout changes required during this round of testing.

<details>
<summary>Tablet Responsive Testing Evidence</summary>

![Tablet Responsive Testing](home/static/images/responsive-tablet-shop-all.png)

</details>

#### Desktop Testing

Desktop responsive testing was carried out using Chrome DevTools at a viewport size of 1440 x 900 pixels.

| Page Tested | Expected Result | Status |
|---|---|---|
| Home | Hero section, navigation and product cards display correctly | Pass |
| Shop All | Product grid, category filters and search display correctly | Pass |
| Product Details | Product image, description and quantity controls align correctly | Pass |
| Shopping Bag | Product information, quantity controls and totals display correctly | Pass |
| Checkout | Customer details, delivery fields and order summary align correctly | Pass |
| Order Confirmation | Order information displays clearly | Pass |
| My Account | Customer details and order history display correctly | Pass |
| Edit Account Details | Form fields and buttons align correctly | Pass |
| Login | Login form and password visibility control display correctly | Pass |
| Registration | Registration form and password visibility controls display correctly | Pass |
| Sign Out | Confirmation message and buttons display correctly | Pass |
| Why Us | Information cards, text and call-to-action button display correctly | Pass |

All desktop layout checks passed, with no additional layout changes required during this round of testing.

<details>
<summary>Desktop Responsive Testing Evidence</summary>

![Desktop Responsive Testing](home/static/images/responsive-desktop-home.png)

</details>

#### Responsive Issues and Fixes

During responsive testing, several layout and spacing issues were identified and resolved to improve the user experience across different screen sizes.

| Issue Identified | Fix Implemented | Retesting Result |
|---|---|---|
| Product grid layout on tablet devices | Adjusted the responsive grid layout | Pass |
| Homepage category card alignment on tablet devices | Adjusted the card layout and spacing | Pass |
| Excessive spacing in the shopping bag summary | Reduced unnecessary spacing | Pass |
| Excessive spacing within the checkout layout | Adjusted spacing between form sections | Pass |

Following these improvements, responsive testing was completed across mobile, tablet and desktop screen sizes. All 12 pages passed the final layout checks, with no further responsive issues identified during testing.


## Bugs and Fixes

### Resolved Issues

#### Automated Testing – Decimal Comparison Error

**Issue:** The shopping bag total test initially failed with the following assertion error:

`AssertionError: Decimal('17.97') != 17.97`

**Cause:** The test compared a Django `Decimal` value with a Python floating-point number.

**Fix:** Imported `Decimal` from Python's `decimal` module and updated the assertions to compare against `Decimal('17.97')`.

**Result:** The test passed after the correction, with all six automated tests completing successfully.

#### Checkout – Shopping Bag Changes Not Reflected in Order

**Issue:** During testing, a customer started checkout with one product but did not complete payment. After returning to the shopping bag and adding another product, the completed order did not display all purchased items.

**Cause:** The checkout process reused an existing unpaid order without updating its saved order line items to match the current shopping bag.

**Fix:** Updated `checkout/views.py` so that when an existing unpaid order is reused, its total is recalculated and its previous line items are replaced with the current shopping bag contents.

**Result:** The checkout was tested again with three products. Order #15 successfully displayed all three purchased items, and the order total of £27.97 matched the checkout summary.

#### Checkout Testing – Missing Order Association

**Issue:** The order line item total test initially failed with the following error:

`IntegrityError: NOT NULL constraint failed: checkout_orderlineitem.order_id`

**Cause:** The test attempted to save an `OrderLineItem` without associating it with an `Order`.

**Fix:** Created a test order using `Order.objects.create()` and added `order=order` when creating the order line item.

**Result:** The test passed successfully, confirming that three products priced at £5.99 each produced a line item total of £17.97.

#### Checkout Automated Testing – Form Field Error

**Issue:** The valid checkout form test failed because the required `first_name` and `last_name` fields were missing.

**Cause:** The checkout form had been updated to use separate first and last name fields, but the automated test still used the original `full_name` field.

**Fix:** Updated the test data in `checkout/tests.py` to include `first_name` and `last_name`.

**Result:** The checkout form test passed successfully, and all 10 automated tests passed.

#### New Products Not Appearing on Heroku

**Issue:** After adding 24 new products through the local Django admin, I noticed they were not appearing on my deployed Heroku website.

**Cause:** The local development database and the Heroku PostgreSQL database are separate. Adding products locally does not automatically transfer them to the live database when deploying the website.

**Fix:** I exported the product data using Django's `dumpdata` command and created a separate JSON file containing the 24 new products. Before importing them, I checked the product IDs, category IDs and image paths, and created a backup of the live Heroku database. I then deployed the JSON file to Heroku and imported the products using `loaddata`.

**Result:** All 24 new products were successfully imported, increasing the total from 13 to 37. I checked the live Django admin and Shop All page and confirmed that the products and their Cloudinary images were displaying correctly.

#### Stripe CLI Authentication Issue

**Issue:** While testing Stripe webhooks locally, the Stripe CLI authentication session expired, preventing webhook testing from continuing.

**Cause:** The Stripe CLI login session was no longer valid and required reauthentication.

**Fix:** Logged back into Stripe using the Stripe CLI and restarted the webhook listener.

**Result:** The webhook listener connected successfully, allowing Stripe payment events to be forwarded to the Django application. Successful payments were then confirmed in Django Admin.

#### Stripe CLI - Incorrect Sandbox Account

**Issue:** Successful test payments were not appearing in the local Stripe webhook listener.

**Cause:** The Stripe CLI was connected to a different sandbox account from the one used by the website.

**Fix:** Used the correct sandbox API key to start the Stripe CLI listener and updated the local webhook signing secret in `env.py`.

**Result:** Payment confirmation events were successfully received by the local webhook listener.

### Stripe Webhook - HTTP 400 Error

**Issue:** The Stripe webhook listener received payment events but returned HTTP 400 responses.

**Cause:** Incorrect indentation placed the HTTP 400 return statement outside the exception block, causing valid webhook requests to be rejected.

**Fix:** Corrected the indentation in `checkout/webhooks.py` so that HTTP 400 responses were only returned when webhook verification failed.

**Result:** Webhook requests were successfully processed and returned HTTP 200 responses.

#### Automated Testing - Minimum Wholesale Quantity

**Issue:** Existing shopping bag tests required updating after the minimum wholesale order quantity was introduced.

**Cause:** The original tests used quantities below the new minimum requirement of 10 units.

**Fix:** Updated `bag/tests.py` to use valid wholesale quantities, adjusted the stock limits and recalculated the expected totals.

**Result:** All six shopping bag automated tests passed successfully.

#### README - File Encoding Issue

**Issue:** Git identified the README as a binary file, and the text displayed unreadable characters in VS Code.

**Cause:** The README had been encoded using UTF-16 instead of UTF-8.

**Fix:** Converted the README to UTF-8 and checked that the original content was preserved.

**Result:** The README displayed correctly in both VS Code and GitHub, including images, tables and navigation links.

#### Checkout - Incorrect Indentation

**Issue:** An indentation error was identified in the checkout calculation logic.

**Cause:** Code within the shopping bag processing loop was incorrectly indented.

**Fix:** Corrected the indentation in `checkout/views.py` to ensure that quantity validation, subtotal calculations and order totals were processed correctly.

**Result:** Checkout functionality was retested successfully, and payments and stock updates worked as expected.

#### Django Secret Key Exposed on GitHub

**Issue:** During development, the Django `SECRET_KEY` was accidentally included directly in `settings.py` and pushed to GitHub.

**Cause:** The secret key had been hardcoded into the settings file instead of being stored securely in an environment variable.

**Fix:** Generated a new Django secret key and stored it in `env.py`. Removed the hardcoded secret key from `settings.py` and updated the configuration to retrieve it from an environment variable.

**Result:** The application now uses the replacement secret key, and the current settings file no longer contains the hardcoded secret.

**Security Note:** The original key was replaced because it had been exposed in the GitHub repository.

## Security and Payment Integration

### Stripe Webhooks

A Stripe webhook was implemented to receive payment confirmation events. When a `payment_intent.succeeded` event is received and verified, the corresponding order is processed and stock levels are updated if the payment has not already been processed.

During testing, an issue was identified where the Stripe CLI was connected to a different sandbox account. This was resolved by using the correct sandbox API key and updating the local webhook signing secret.

An indentation error in the webhook handler was also identified and corrected.

Testing on the deployed Heroku website confirmed that stock reduced from 100 to 90 following a successful test purchase of 10 units. A subsequent check confirmed that stock remained at 90.

### Duplicate Order Prevention

A `pending_order_id` was stored in the Django session to reuse an existing unpaid order during repeated checkout submissions. A Stripe idempotency key was also added when creating the PaymentIntent.

Testing confirmed that repeated checkout submissions did not create additional orders in the tested session. After a successful payment, the shopping bag and pending order were cleared, allowing a new order to be created.

### Security

Stripe API keys and the webhook signing secret are accessed through environment variables rather than being written directly into the Django settings file.

### Further Testing Required 

Further testing could include interrupted payments and simultaneous purchases by multiple customers to verify stock availability and payment handling under concurrent usage.

## Deployment

### Heroku Deployment

The Case & Connect Wholesalers website was deployed to Heroku using GitHub for version control, Heroku PostgreSQL for the production database and Cloudinary for media storage.

The deployment process involved the following steps:

1. Log in to Heroku and create a new application.
2. Choose a unique application name and select the appropriate region.
3. Add the Heroku PostgreSQL database.
4. Configure the required environment variables in the Heroku Settings tab.
5. Ensure that `requirements.txt` and `Procfile` are included in the GitHub repository.
6. Configure Django's production settings, including `DEBUG=False` and `ALLOWED_HOSTS`.
7. Navigate to the Deploy tab in Heroku.
8. Select GitHub as the deployment method.
9. Connect the Case & Connect Wholesalers repository.
10. Select the main branch and click Deploy Branch.
11. Once deployment is successful, click Open App.
12. Test the deployed website to confirm that functionality, product images, database records and Stripe test payments work correctly.

### Environment Variables

Environment variables were used to store sensitive configuration information securely, rather than hardcoding credentials into the project files.

The following environment variables were configured for the project:

| Environment Variable | Purpose |
| --- | --- |
| `SECRET_KEY` | Django application security |
| `DATABASE_URL` | Connection to the PostgreSQL database |
| `CLOUDINARY_URL` | Cloudinary media storage configuration |
| `STRIPE_PUBLIC_KEY` | Stripe payment integration |
| `STRIPE_SECRET_KEY` | Server-side Stripe payment processing |
| `STRIPE_WH_SECRET` | Stripe webhook signature verification |

For local development, sensitive credentials are stored in `env.py`, which is excluded from version control through `.gitignore`.

For production, environment variables are configured through the Heroku Config Vars section.

Stripe operates in test mode for this educational project, and no real payments are processed.

### Local Deployment

To run the project locally, follow the steps below:

1. Clone the GitHub repository:

   `git clone https://github.com/tadavis25/case-and-connect-wholesalers.git`

2. Open the project folder in VS Code.
3. Create a virtual environment:

   `python -m venv .venv`

4. Activate the virtual environment on Windows:

   `.venv\Scripts\activate`

5. Install the required dependencies:

   `pip install -r requirements.txt`

6. Create an `env.py` file in the project root and configure the required environment variables listed above.
7. Ensure that `env.py` is included in `.gitignore`.
8. Apply the database migrations:

   `python manage.py migrate`

9. Create a superuser to access the Django administration panel:

   `python manage.py createsuperuser`

10. Start the development server:

    `python manage.py runserver`

11. Open `http://127.0.0.1:8000/` in a web browser.

Valid Stripe test credentials and Cloudinary configuration are required to test payment processing and media storage functionality.

## Credits

### Code and Learning Resources

- [Code Institute](https://codeinstitute.net/) – Learning materials and the Boutique Ado walkthrough provided guidance throughout the development of this project.
- [Django Documentation](https://docs.djangoproject.com/) – Reference for Django functionality and configuration.
- [Bootstrap 5.3.8](https://getbootstrap.com/) – Responsive layouts, styling and components.
- [Stripe Documentation](https://docs.stripe.com/) – Guidance for payment integration and webhook configuration.
- [ChatGPT](https://chatgpt.com/) – AI assistance was used throughout development for code generation, explanations, debugging, troubleshooting, testing and README documentation.

### Images and Icons

- [Adobe Firefly](https://firefly.adobe.com/) – Used to generate all product images for the website.
- [Icons8](https://icons8.com/) – Mobile charger icon used as the website favicon and logo.
- [Font Awesome](https://fontawesome.com/) – Used for navigation, social media and other interface icons throughout the website.

### Acknowledgements

- My mentor for providing guidance, constructive feedback and recommendations throughout the development process.
- Code Institute for providing the learning materials and resources required to complete this project.
- My sister for taking the time to test the website and provide valuable feedback that contributed to improvements in functionality and usability.


## Reflections

Developing Case & Connect Wholesalers has been a challenging but rewarding experience. This project has allowed me to build on the knowledge gained throughout the course and develop a better understanding of full-stack development using Django.

One of the biggest challenges was implementing Stripe payments and ensuring that duplicate orders were not created during repeated checkout submissions. Through testing and debugging, I developed a better understanding of how payments, sessions and database records work together.

I also gained experience in managing local and live databases, deploying updates to Heroku and handling environment variables securely.

Manual and automated testing helped me identify issues that I may not have noticed during development. Lighthouse testing also helped me understand the importance of accessibility, responsive design, correct heading structures and SEO.

Although I encountered several difficulties throughout the project, resolving these issues helped me improve my problem-solving skills and recognise the importance of testing throughout the development process.

Compared to my previous projects, I carried out more testing throughout the development process rather than leaving most of the testing until the end. This included both manual and automated testing, which helped me identify and resolve issues as the project progressed.

If I were to develop this project again, I would continue this approach but improve it further by writing more automated tests for individual features and documenting my test results as I complete them. This would make the final testing and documentation process more manageable.

Overall, this project has helped me develop my technical skills and gain more confidence in building and deploying a full-stack e-commerce application.