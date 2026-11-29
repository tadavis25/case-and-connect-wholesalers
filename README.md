# case-and-connect-wholesalers

![Mockup](home/static/images/mockups.webp)

## Live Site
Live Website:
https://case-connect-wholesalers-ce5fe481ff43.herokuapp.com/

Repository:
https://github.com/tadavis25/case-and-connect-wholesalers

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
   - [Typography](#typography)
   - [Images](#images)
   - [Wireframes](#wireframes)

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
   - [Database](#database)
   - [Stripe](#stripe)
   - [Cloud Services and Deployment](#cloud-services-and-deployment)
   - [Development and Version Control](#development-and-version-control)
   - [Design and Optimisation Tools](#design-and-optimisation-tools)

7. ## [Testing](#testing)
   - [W3C HTML Validation](#w3c-html-validation)
   - [W3C CSS Validation](#w3c-css-validation)
   - [JavaScript Validation](#javascript-validation)
   - [Python Validation](#python-validation)
   - [Lighthouse Testing](#lighthouse-testing)
   - [Mobile Lighthouse Testing](#mobile-lighthouse-testing)
   - [Desktop Lighthouse Testing](#desktop-lighthouse-testing)
   - [Lighthouse Issues and Fixes](#lighthouse-issues-and-fixes)
   - [Manual Testing](#manual-testing)
   - [Shopping Bag Functionality Testing](#shopping-bag-functionality-testing)
   - [Automated Testing](#automated-testing)
   - [Shopping Bag Automated Tests](#shopping-bag-automated-tests)
   - [Checkout Automated Tests](#checkout-automated-tests)
   - [Stripe Payment Testing](#stripe-payment-testing)
   - [Stock Management Testing](#stock-management-testing)
   - [Checkout Bag Changes Testing](#checkout-bag-changes-testing)
   - [My Account Manual Testing](#my-account-manual-testing)
   - [Live Website Testing](#live-website-testing)
   - [Live Product and Image Testing](#live-product-and-image-testing)
   - [Live Checkout and Order Testing](#live-checkout-and-order-testing)
   - [User Feedback Testing](#user-feedback-testing)
   - [Responsive Testing](#responsive-testing)

8. ## [Bugs and Fixes](#bugs-and-fixes)

9. ## [Security and Payment Integration](#security-and-payment-integration)
   - [Stripe Webhooks](#stripe-webhooks)
   - [Duplicate Order Prevention](#duplicate-order-prevention)
   - [Security](#security)

10. ## [Deployment](#deployment)
    - [Heroku Deployment](#heroku-deployment)
    - [Environment Variables](#environment-variables)
    - [Local Deployment](#local-deployment)

11. ## [Credits](#credits)
    - [Code](#code)
    - [AI](#ai)
    - [Media](#media)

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

### Typography

### Images

### Wireframes

### Shopping Bag Functionality Testing

Test |	Expected Result |	Actual Result |	Status |
|---|---|---|---|
|Add product to bag |	Product appears in shopping bag |	Product added successfully |	Pass |
|Remove product |	Product disappears and total updates |	Product removed successfully |	Pass |
|Increase quantity from 1 to 3 |	Subtotal and total recalculate |	Both updated to £26.97 | Pass |
|Decrease quantity from 3 to 2 |	Subtotal and total recalculate |	Both updated to £17.98 | Pass |
|Enter quantity of 0 |	Browser prevents submission	| Validation warning displayed |	Pass |
|Enter quantity above stock | Browser prevents submission | Validation warning displayed | Pass |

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

### Checkout Automated Tests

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

### Live Product and Image Testing

After importing 24 additional products into the Heroku PostgreSQL database, I carried out manual testing to confirm that the products and their images displayed correctly on the deployed website.

| Test | Expected Result | Actual Result | Status |
| --- | --- | --- | --- |
| Check live Django admin | All 37 products are available | All 37 products appeared | Pass |
| Check Shop All page | All imported products are displayed | All 37 products were available | Pass |
| Check product images | Product images load correctly | All new product images displayed successfully | Pass |
| Check original products | Existing products remain available | Original 13 products remained available | Pass |
| Check White USB Hub image | Image loads from Cloudinary | Image displayed successfully | Pass |

**Test Results:** All five manual product and image tests passed successfully on the deployed Heroku website.

### Live Checkout and Order Testing

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Display order confirmation number | Order number appears after successful payment | Order #69 displayed on confirmation page | Pass |
| Clear shopping bag after payment | Shopping bag becomes empty after successful payment | Shopping bag was empty after order #69 | Pass |
| Save completed order | Completed order appears in customer's Recent Orders | Order #69 appeared in Recent Orders | Pass |
| Check for duplicate orders | Completed order appears only once | Order #69 appeared only once | Pass |
| Refresh Recent Orders | Refreshing My Account does not create another order | Order #69 remained visible only once | Pass |

**Test Results:** All five live checkout and order tests passed successfully. Order #69 was confirmed, the shopping bag cleared, and no duplicate order was observed during testing.

## Lighthouse Testing

### Mobile Lighthouse Testing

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

### Desktop Lighthouse Testing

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

### Lighthouse Issues and Fixes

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

## Bugs and Fixes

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

### New Products Not Appearing on Heroku

**Issue:** After adding 24 new products through the local Django admin, I noticed they were not appearing on my deployed Heroku website.

**Cause:** The local development database and the Heroku PostgreSQL database are separate. Adding products locally does not automatically transfer them to the live database when deploying the website.

**Fix:** I exported the product data using Django's `dumpdata` command and created a separate JSON file containing the 24 new products. Before importing them, I checked the product IDs, category IDs and image paths, and created a backup of the live Heroku database. I then deployed the JSON file to Heroku and imported the products using `loaddata`.

**Result:** All 24 new products were successfully imported, increasing the total from 13 to 37. I checked the live Django admin and Shop All page and confirmed that the products and their Cloudinary images were displaying correctly.

## Stripe CLI Authentication Issue

**Issue:** While testing Stripe webhooks locally, the Stripe CLI authentication session expired, preventing webhook testing from continuing.

**Cause:** The Stripe CLI login session was no longer valid and required reauthentication.

**Fix:** Logged back into Stripe using the Stripe CLI and restarted the webhook listener.

**Result:** The webhook listener connected successfully, allowing Stripe payment events to be forwarded to the Django application. Successful payments were then confirmed in Django Admin.

### Django Secret Key Exposed on GitHub

**Issue:** During development, the Django `SECRET_KEY` was accidentally included directly in `settings.py` and pushed to GitHub.

**Cause:** The secret key had been hardcoded into the settings file instead of being stored securely in an environment variable.

**Fix:** Generated a new Django secret key and stored it in `env.py`. Removed the hardcoded secret key from `settings.py` and updated the configuration to retrieve it from an environment variable.

**Result:** The application now uses the replacement secret key, and the current settings file no longer contains the hardcoded secret.

**Security Note:** The original key was replaced because it had been exposed in the GitHub repository.


### Stripe Payment Testing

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

**Test Results:** All three stock management tests passed successfully.

### Checkout Bag Changes Testing

Additional manual testing was carried out to verify that changes to the shopping bag were reflected in the final order.

During testing, checkout was started without completing payment. The shopping bag was then updated with additional products before returning to checkout.

The checkout process was updated to refresh the existing unpaid order's line items and total to match the current shopping bag.

**Result:** Pass — Order #15 was completed successfully with all three products displayed in the customer's order history. The order total was £27.97, matching the checkout summary.

### My Account Manual Testing

Manual testing was carried out to verify that customers could view their account information and completed orders.

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Access My Account | Account page displays for logged-in users | Account page displayed successfully | Pass |
| View completed orders | Paid orders appear in order history | Completed orders displayed successfully | Pass |
| View order details | Product names, quantities and prices are displayed | Order #15 displayed all three purchased products | Pass |
| Check order total | Total matches the completed checkout | Order #15 displayed the correct total of £27.97 | Pass |
| Order history sorting | Most recent orders appear first | Order #15 appeared above previous orders | Pass |

**Test Results:** All five manual My Account tests passed successfully.


**Stripe Webhooks**

A Stripe webhook was implemented to receive payment confirmation events. When a `payment_intent.succeeded` event is received and verified, the corresponding order is processed and stock levels are updated if the payment has not already been processed.

During testing, an issue was identified where the Stripe CLI was connected to a different sandbox account. This was resolved by using the correct sandbox API key and updating the local webhook signing secret.

An indentation error in the webhook handler was also identified and corrected.

Testing on the deployed Heroku website confirmed that stock reduced from 100 to 90 following a successful test purchase of 10 units. A subsequent check confirmed that stock remained at 90.

**Duplicate Order Prevention**

A `pending_order_id` was stored in the Django session to reuse an existing unpaid order during repeated checkout submissions. A Stripe idempotency key was also added when creating the PaymentIntent.

Testing confirmed that repeated checkout submissions did not create additional orders in the tested session. After a successful payment, the shopping bag and pending order were cleared, allowing a new order to be created.

**Security**

Stripe API keys and the webhook signing secret are accessed through environment variables rather than being written directly into the Django settings file.

**Further Testing Required**

Further testing could include interrupted payments and simultaneous purchases by multiple customers to verify stock availability and payment handling under concurrent usage.

## Technologies Used
### Stripe 

- **Stripe API** – Used to process secure online payments during checkout.
- **Stripe Payment Element** – Used to display the payment form and collect payment details securely.
- **Stripe Webhooks** – Used to notify the Django application when a payment succeeds and update the order's payment status.
- **Stripe CLI** – Used during local development to test and forward webhook events to the Django application.


## Reflections

Developing Case & Connect Wholesalers has been a challenging but rewarding experience. This project has allowed me to build on the knowledge gained throughout the course and develop a better understanding of full-stack development using Django.

One of the biggest challenges was implementing Stripe payments and ensuring that duplicate orders were not created during repeated checkout submissions. Through testing and debugging, I developed a better understanding of how payments, sessions and database records work together.

I also gained experience in managing local and live databases, deploying updates to Heroku and handling environment variables securely.

Manual and automated testing helped me identify issues that I may not have noticed during development. Lighthouse testing also helped me understand the importance of accessibility, responsive design, correct heading structures and SEO.

Although I encountered several difficulties throughout the project, resolving these issues helped me improve my problem-solving skills and recognise the importance of testing throughout the development process.

Compared to my previous projects, I carried out more testing throughout the development process rather than leaving most of the testing until the end. This included both manual and automated testing, which helped me identify and resolve issues as the project progressed.

If I were to develop this project again, I would continue this approach but improve it further by writing more automated tests for individual features and documenting my test results as I complete them. This would make the final testing and documentation process more manageable.

Overall, this project has helped me develop my technical skills and gain more confidence in building and deploying a full-stack e-commerce application.