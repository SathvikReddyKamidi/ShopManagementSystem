To run the project:

1. Start MongoDB (make sure MongoDB server is running on `mongodb://localhost:27017/`).

2. Start the backend (Flask + MongoDB):
   - Open Command Prompt.
   - Go to backend folder:  
     `cd "D:\NoSql project\IceCream\backend"`
   - Activate virtual environment:  
     `newvenv\Scripts\activate`
   - Run the Flask app:  
     `python app.py`  
   - Backend runs at: `http://localhost:8000`

3. (Optional) Initialize database sample data:
   - In the same activated venv, go to db_info folder (if you created it):  
     `cd "D:\NoSql project\IceCream\backend\db_info"`
   - Run:  
     `python init_db.py`

4. Start the frontend (Vue):
   - Open a new Command Prompt.
   - Go to frontend folder:  
     `cd "D:\NoSql project\IceCream\frontend"`
   - Install dependencies (first time only):  
     `npm install`
   - Run Vue dev server:  
     `npm run dev`
   - Open the URL shown in the terminal (usually `http://localhost:5173/`) in your browser.

5. Use the app:
   - Open the frontend URL.
   - Login or register.
   - Test customer (browse, cart, place order) and admin (manage products, mark orders done) features.