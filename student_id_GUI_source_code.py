import psycopg2
import psycopg2.extras
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from psycopg2 import errors


root = tk.Tk()

leftFrame = tk.Frame(root, bg='yellow')
leftFrame.pack(side='left', fill='y', expand=False)

canvas = tk.Canvas(leftFrame,width=340)
canvas.pack(side='left', fill='y', expand=True)

scrollbar = tk.Scrollbar(leftFrame, orient='vertical', command=canvas.yview)
scrollbar.pack(side='right', fill='y')

canvas.configure(yscrollcommand=scrollbar.set)
scrollableLeft = tk.Frame(canvas)

canvas.create_window((0, 0), window=scrollableLeft, anchor='nw')
scrollableLeft.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))



categoryFrame = tk.Frame(scrollableLeft,borderwidth=3,relief='ridge')
categoryFrame.grid(row=0, column=0,sticky='nsew')

query3Frame = tk.Frame(scrollableLeft,borderwidth=3,relief='ridge')
query3Frame.grid(row=1,column=0,sticky='nsew')

query4Frame = tk.Frame(scrollableLeft,borderwidth=3,relief='ridge')
query4Frame.grid(row=2,column=0,sticky='nsew')

query5Frame = tk.Frame(scrollableLeft,borderwidth=3,relief='ridge')
query5Frame.grid(row=3,column=0,sticky='nsew')

query6Frame = tk.Frame(scrollableLeft,borderwidth=3,relief='ridge')
query6Frame.grid(row=4,column=0,sticky='nsew')

query7Frame = tk.Frame(scrollableLeft,borderwidth=3,relief='ridge')
query7Frame.grid(row=5,column=0,sticky='nsew')

query8Frame = tk.Frame(scrollableLeft,borderwidth=3,relief='ridge')
query8Frame.grid(row=6,column=0,sticky='nsew')

query9Frame = tk.Frame(scrollableLeft,borderwidth=3,relief='ridge')
query9Frame.grid(row=7,column=0,sticky='nsew')

finalqueryFrame = tk.Frame(scrollableLeft,borderwidth=3,relief='ridge')
finalqueryFrame.grid(row=8,column=0,sticky='nsew')



rightFrame = tk.Frame(root)
rightFrame.pack(side='left', fill='both',expand=True)







def getConn():
    pwFile = open("passwords.pw", "r")
    pw = pwFile.read();
    pwFile.close()
    connStr = "host='localhost' \
               dbname='royalreads' user='postgres' password = " + pw  
    
    conn=psycopg2.connect(connStr)          
    return  conn
try:
    conn=None   
    conn=getConn()
    cur = conn.cursor()
   
     
except Exception as e:
    print (e)



root.title("RoyalReads Inc.")
root.geometry("1600x1000")





defaultOpen=tk.IntVar(value=1)



def clear_table(x):
    for item in x.get_children():
        x.delete(item)



currentTable = None


#test 1,2 and 10

tk.Label(categoryFrame, text="Category Table").grid(row=0, column=0, columnspan=2, sticky='w')

categoryTable = ttk.Treeview(rightFrame,columns=('CategoryID','Name','CategoryType'),show='headings')
categoryTable.heading('CategoryID',text = 'CategoryID')
categoryTable.heading('Name',text = 'Name')
categoryTable.heading('CategoryType',text = 'CategoryType')
categoryTable.grid_remove()



def addCategory():
    try:
        cur.execute("INSERT INTO public.Category VALUES(%s, %s, %s)", (categoryIDinput.get(), nameInput.get(), typeInput.get().lower()))
        conn.commit()
    except Exception as e:
        conn.rollback()
        messagebox.showerror("Add Error",e)



def delCategory():
    try:
        cur.execute("DELETE FROM Category WHERE categoryid = %s;", (categoryIDinput.get(),))
        conn.commit()
    except Exception as e:
        conn.rollback()
        messagebox.showerror("Deleting Error",e)




def showCategory():
    try:
        global currentTable
        
        if currentTable is None:
            clear_table(categoryTable)
            categoryTable.grid(row=3,column=18,sticky='ne')
            cur.execute('SELECT * FROM public.Category')
            wait = cur.fetchall()

            for row in wait:
                categoryTable.insert(parent='',index=0, values=row)
            categoryTable.pack(expand=True,fill='both')
            currentTable = categoryTable
        else:
            currentTable.pack_forget()
            currentTable = None

    except:
        conn.rollback()
        messagebox.showerror("Show Error",e)
        


tk.Label(categoryFrame, text="Category ID : ").grid(row=1, column=0,sticky='e')
tk.Label(categoryFrame, text="Name : ").grid(row=2, column=0,sticky='e')
tk.Label(categoryFrame, text="Type : ").grid(row=3, column=0,sticky='e')



categoryIDinput = tk.Entry(categoryFrame)
categoryIDinput.grid(row=1, column=1)
nameInput = tk.Entry(categoryFrame)
nameInput.grid(row=2, column=1)
typeInput = tk.Entry(categoryFrame)
typeInput.grid(row=3, column=1,)


query1Button = tk.Button(categoryFrame,text="Add",width=20, command=addCategory).grid(row=5, column=1)
delCategories = tk.Button(categoryFrame,text="Delete",width=20, command=delCategory).grid(row=6, column=1)
showCategories = tk.Button(categoryFrame,text="Show",width=20, command=showCategory).grid(row=7, column=1)

# ------------------------------------------------------------------------------------------------------------------------------------
#test 3

tk.Label(query3Frame, text="Book Report").grid(row=0, column=0, columnspan=2, sticky='w')


bookTable = ttk.Treeview(rightFrame,columns=('CategoryID','Title','AvgPrice'),show='headings')
bookTable.heading('CategoryID',text = 'CategoryID')
bookTable.heading('Title',text = 'Num Of Titles')
bookTable.heading('AvgPrice',text = 'Average Price')
bookTable.grid_remove()



def bookReport():
    global currentTable
    try:
        if currentTable is None:    
            clear_table(bookTable)
            bookTable.grid(row=3,column=18,sticky='ne')
            cur.execute("SELECT CategoryID,COUNT(Title),ROUND(AVG(Price),2)FROM public.Book GROUP BY CategoryID;")
            wait = cur.fetchall()
            for row in wait:
                bookTable.insert(parent='',index=0, values=row)

            cur.execute("SELECT 'total' as Total ,COUNT(Title), ROUND(AVG(Price),2) FROM Book;")
            wait = cur.fetchall()
            for row in wait:
                bookTable.insert(parent='',index=0, values=row)

            bookTable.pack(expand=True,fill='both')
            currentTable = bookTable
        else:
            currentTable.pack_forget()
            currentTable = None
    except Exception as e:
        conn.rollback()
        messagebox.showerror("Show Error",e)



query3Button = tk.Button(query3Frame,text='report',width=20,command=bookReport).grid(column=1,row=1,sticky='e')


# ------------------------------------------------------------------------------------------------------------------------------------
#test 4


query4Table = ttk.Treeview(rightFrame,columns=('year','month','totalorder','bookid','title','total','total_sale','retail'),show='headings')
query4Table.column("# 1",anchor='e',width=80)
query4Table.column("# 2",anchor='e',width=80)
query4Table.column("# 3",anchor='e',width=80)
query4Table.column("# 4",anchor='e',width=80)
query4Table.column("#5",anchor='e',width=80)
query4Table.column("# 6",anchor='e',width=80)
query4Table.column("# 7",anchor='e',width=80)
query4Table.column("# 8",anchor='e',width=80)


query4Table.heading('year',text = 'Year')
query4Table.heading('month',text = 'Month')
query4Table.heading('totalorder',text = 'Total Orders')
query4Table.heading('bookid',text = 'Book ID')
query4Table.heading('title',text = 'Title')
query4Table.heading('total',text = 'Total')
query4Table.heading('total_sale',text = 'Total Sales')
query4Table.heading('retail',text = 'Retail')
query4Table.grid_remove()   



def searchPublisher():
    global currentTable
    try:
        if currentTable is None:
            clear_table(query4Table)
            cur.execute("""SELECT 
                            EXTRACT(YEAR FROM ShopOrder.OrderDate) AS year,
                            EXTRACT(MONTH FROM ShopOrder.OrderDate) AS month,
                            COUNT(ShopOrder.ShopOrderID) AS total_orders,
                            Book.BookID,
                            Book.Title,  
                            SUM(Orderline.Quantity) AS total,
                            SUM(Orderline.Quantity * Orderline.UnitSellingPrice) AS Total_sale,
                            SUM(Book.Price * Orderline.Quantity) AS Retail_price
                            FROM Book
                            INNER JOIN Publisher ON Publisher.PublisherID=Book.PublisherID
                            INNER JOIN Orderline ON Orderline.BookID=Book.BookID
                            INNER JOIN ShopOrder ON shoporder.shoporderid=Orderline.ShopOrderID
                            WHERE Publisher.Name=%s 
                            GROUP BY 
                            EXTRACT(YEAR FROM ShopOrder.OrderDate),
                            EXTRACT(MONTH FROM ShopOrder.OrderDate),
                            Book.BookID,
                            Book.Title
                            ORDER BY year,month,Book.BookID;""", (pubNameInput.get(),))
            wait = cur.fetchall()
            for row in wait:
                query4Table.insert(parent='',index=0, values=row)

            query4Table.grid(row=3,column=18,sticky='ne')
            query4Table.pack(expand=True,fill='both')
            currentTable = query4Table

        else:
            currentTable.pack_forget()
            currentTable = None
    except Exception as e:
            conn.rollback()
            messagebox.showerror('Error',e)

tk.Label(query4Frame, text="Search By Publisher").grid(row=0, column=0, columnspan=2, sticky='w')

tk.Label(query4Frame, text="Publisher Name :").grid(row=1, column=0,sticky='e')
pubNameInput = tk.Entry(query4Frame)
pubNameInput.grid(row=1, column=1,sticky='w')

query4Button = tk.Button(query4Frame,text='Search',width=15,command=searchPublisher).grid(column=1,row=2)


# ------------------------------------------------------------------------------------------------------------------------------------


query5Table = ttk.Treeview(rightFrame,columns=('orderdate','shoporderid','price','usp','quantity','ordervalue','name'),show='headings')
query5Table.column("# 1",anchor='e',width=80)
query5Table.column("# 2",anchor='e',width=80)
query5Table.column("# 3",anchor='e',width=80)
query5Table.column("# 4",anchor='e',width=80)
query5Table.column("#5",anchor='e',width=80)
query5Table.column("# 6",anchor='e',width=80)
query5Table.column("# 7",anchor='e',width=80)


query5Table.heading('orderdate',text = 'Order Date')
query5Table.heading('shoporderid',text = 'Shop Order ID')
query5Table.heading('price',text = 'Price')
query5Table.heading('usp',text = 'Unit Selling Price')
query5Table.heading('quantity',text = 'Quantity')
query5Table.heading('ordervalue',text = 'Order Value')
query5Table.heading('name',text = 'Name')
query5Table.grid_remove()




def searchBookID():
    global currentTable
    try:
        if currentTable is None:
            clear_table(query5Table)
            cur.execute("""SELECT 
                            ShopOrder.OrderDate,
                            ShopOrder.ShopOrderID,
                            Book.Price,
                            Orderline.UnitSellingPrice,
                            Orderline.Quantity,
                            SUM(Orderline.UnitSellingPrice * Orderline.Quantity) AS order_value,
                            Shop.Name
                            FROM Orderline
                            INNER JOIN ShopOrder ON ShopOrder.ShopOrderID=Orderline.ShopOrderID
                            INNER JOIN Book ON Book.BookID=Orderline.BookID
                            INNER JOIN Shop ON Shop.ShopID=ShopOrder.ShopID
                            WHERE Book.BookID=%s
                            GROUP BY
                            ShopOrder.OrderDate,
                            ShopOrder.ShopOrderID,
                            Book.Price,
                            Orderline.UnitSellingPrice,
                            Orderline.Quantity,
                            Shop.Name;
                            """, (bookIDInput.get(),))
            wait = cur.fetchall()
            for row in wait:
                query5Table.insert(parent='',index=0, values=row)

            cur.execute("""SELECT 
                        'total' AS total,
                        SUM(Orderline.Quantity) AS total_copies,
                        SUM(Orderline.UnitSellingPrice * Orderline.Quantity) AS total_sale_value
                        FROM Orderline
                        INNER JOIN Book ON Book.BookID = Orderline.BookID
                        WHERE Book.BookID = %s;""", (bookIDInput.get(),))
            wait = cur.fetchall()
            
            for row in wait:
                query5Table.insert(parent='',index=0, values=row)
            
            currentTable = query5Table
            query5Table.grid(row=3,column=18,sticky='ne')
            query5Table.pack(expand=True,fill='both')


        else:
            currentTable.pack_forget()
            currentTable = None
    except Exception as e:
        conn.rollback()
        messagebox.showerror('Error',e)


tk.Label(query5Frame, text="Search By BookID").grid(row=0, column=0, columnspan=2, sticky='w')

tk.Label(query5Frame, text="Book ID : ").grid(row=1, column=0,sticky='e')
bookIDInput = tk.Entry(query5Frame)
bookIDInput.grid(row=1, column=1)

query5Button = tk.Button(query5Frame,text='Search',width=20,command=searchBookID).grid(column=1,row=2)



# ------------------------------------------------------------------------------------------------------------------------------------


def salesRepDate():
    global currentTable
    try:
        if currentTable is None:
            clear_table(query6Table)
            cur.execute("""SELECT 
                            SalesRep.Name,SalesRep.SalesRepID,
                            COALESCE(SUM(Orderline.Quantity * Orderline.UnitSellingPrice)) AS total_value,
                            COALESCE(SUM(Orderline.Quantity)) AS total_count
                            FROM SalesRep
                            LEFT JOIN ShopOrder ON ShopOrder.SalesRepID=SalesRep.SalesRepID  
    LEFT JOIN Orderline ON Orderline.ShopOrderID=ShopOrder.ShopOrderID AND ShopOrder.OrderDate BETWEEN %s AND %s
                            GROUP BY SalesRep.Name,SalesRep.SalesRepID
                            ORDER BY total_value DESC NULLS LAST;

                            """, (startDateYearInput.get() + '-' + startDateMonthInput.get() + '-' + startDateDayInput.get(),
                                  endDateYearInput.get() + '-' + endDateMonthInput.get() + '-' + endDateDayInput.get()))
            wait = cur.fetchall()
            for row in wait:
                query6Table.insert(parent='',index=0, values=row)
            query6Table.grid(row=3,column=18,sticky='ne')
            query6Table.pack(expand=True,fill='both')
            currentTable = query6Table

        else:
            currentTable.pack_forget()
            currentTable = None
    except Exception as e:
        print(e)
        conn.rollback()
        messagebox.showerror('Error',e)


query6Table = ttk.Treeview(rightFrame,columns=('name','srid','totalvalue','totalcount'),show='headings')
query6Table.column("# 1",anchor='e',width=80)
query6Table.column("# 2",anchor='e',width=80)
query6Table.column("# 3",anchor='e',width=80)
query6Table.column("# 4",anchor='e',width=80)


query6Table.heading('name',text = 'Name')
query6Table.heading('srid',text = 'Sales Rep ID')
query6Table.heading('totalvalue',text = 'Total Value')
query6Table.heading('totalcount',text = 'Total Count')


tk.Label(query6Frame, text="Sales Rep Search").grid(row=0, column=0, columnspan=2, sticky='w')

tk.Label(query6Frame, text="From (YYYY/MM/DD):  ").grid(row=1, column=0,sticky='e')
tk.Label(query6Frame, text="To (YYYY/MM/DD):  ").grid(row=2, column=0,sticky='e')


startDateDayInput = tk.Entry(query6Frame,width=3)
startDateDayInput.grid(row=1, column=3)

startDateMonthInput = tk.Entry(query6Frame,width=5)
startDateMonthInput.grid(row=1, column=2,padx=10)

startDateYearInput = tk.Entry(query6Frame,width=7)
startDateYearInput.grid(row=1, column=1)

endDateDayInput = tk.Entry(query6Frame,width=3)
endDateDayInput.grid(row=2, column=3)

endDateMonthInput = tk.Entry(query6Frame,width=5)
endDateMonthInput.grid(row=2, column=2,padx=10)

endDateYearInput = tk.Entry(query6Frame,width=7)
endDateYearInput.grid(row=2, column=1)

query6Button = tk.Button(query6Frame,text='Search',width=15,command=salesRepDate)
query6Button.grid(column=1,row=3,columnspan=3)


# ------------------------------------------------------------------------------------------------------------------------------------


def discountCategory():

    global currentTable
    try:
        if currentTable is None:
            clear_table(query7Table)
            cur.execute("""SELECT 
                            Book.BookID,
                            Book.Title,
                            Book.Price,
                            Book.PublisherID,
                            ROUND((Book.Price * (1-%s/100.0 )),2) AS discounted_price
                            FROM Book
                            WHERE Book.CategoryID = %s;
                            """, (DiscountInput.get(), categoryIDinput7.get()))
            wait = cur.fetchall()
            for row in wait:
                query7Table.insert(parent='',index=0, values=row)
            query7Table.grid(row=3,column=18,sticky='ne')
            query7Table.pack(expand=True,fill='both')


            currentTable = query7Table

        else:
            currentTable.pack_forget()
            currentTable = None
    except Exception as e:
        print(e)
        conn.rollback()
        messagebox.showerror('Error',e)


query7Table = ttk.Treeview(rightFrame,columns=('bookid','title','price','publisherid','dp'),show='headings')
query7Table.column("# 1",anchor='e',width=80)
query7Table.column("# 2",anchor='e',width=80)
query7Table.column("# 3",anchor='e',width=80)
query7Table.column("# 4",anchor='e',width=80)
query7Table.column("# 5",anchor='e',width=80)



query7Table.heading('bookid',text = 'Book ID')
query7Table.heading('title',text = 'Title')
query7Table.heading('price',text = 'Price')
query7Table.heading('publisherid',text = 'Publisher ID')
query7Table.heading('dp',text = 'Discounted Price')

tk.Label(query7Frame, text="Search With Discount").grid(row=0, column=0, columnspan=2, sticky='w')

tk.Label(query7Frame, text="Discount % :   ").grid(row=1, column=0,sticky='e')
tk.Label(query7Frame, text="Category ID : ").grid(row=2, column=0,sticky='e')

DiscountInput = tk.Entry(query7Frame,width=5)
DiscountInput.grid(row=1, column=1)

categoryIDinput7 = tk.Entry(query7Frame,width=5)
categoryIDinput7.grid(row=2, column=1)

query7Button = tk.Button(query7Frame,text='Search',width=15,command=discountCategory)
query7Button.grid(column=1,row=3,columnspan=3)



# ------------------------------------------------------------------------------------------------------------------------------------
#insert orderline test

def insertOrderline():
    try:
        cur.execute("INSERT INTO public.OrderLine (ShopOrderID, BookID, Quantity, UnitSellingPrice) VALUES (%s, %s, %s, %s);",
                    (orderIDInput.get(), bookIDInput8.get(), quantityInput.get(), ppuInput.get()))
        conn.commit()
    except Exception as e:
        conn.rollback()
        messagebox.showerror('Unable to add Orderline.',e)



tk.Label(query8Frame,text="Add Orderline  ").grid(row=0, column=0,sticky='nswe')
tk.Label(query8Frame, text="Order ID:   ").grid(row=1, column=0,sticky='nswe')
tk.Label(query8Frame, text="Book ID : ").grid(row=2, column=0,sticky='nswe')
tk.Label(query8Frame, text="Quantity : ").grid(row=3, column=0,sticky='nswe')
tk.Label(query8Frame, text="Price Per Unit : ").grid(row=4, column=0,sticky='nswe')


orderIDInput = tk.Entry(query8Frame,width=20)
orderIDInput.grid(row=1, column=1)

bookIDInput8 = tk.Entry(query8Frame,width=20)
bookIDInput8.grid(row=2, column=1)

quantityInput = tk.Entry(query8Frame,width=20)
quantityInput.grid(row=3, column=1)

ppuInput = tk.Entry(query8Frame,width=20)
ppuInput.grid(row=4, column=1)

query8Button = tk.Button(query8Frame,text='Add',width=15,command=insertOrderline)
query8Button.grid(column=1,row=23,columnspan=3)

# ------------------------------------------------------------------------------------------------------------------------------------
#dispatch test

def dispatch():
    try:
        cur.execute("UPDATE ShopOrder SET status = 'Dispatched' WHERE ShopOrderID=%s", (orderDispatchInput.get(),))
        conn.commit()
    except Exception as e:
        conn.rollback()
        messagebox.showerror('Error',e)
        


tk.Label(query9Frame,text="Order ID For Dispatch:").grid(row=0, column=0,sticky='nswe')

orderDispatchInput = tk.Entry(query9Frame,width=20)
orderDispatchInput.grid(row=0, column=1)

query9Button = tk.Button(query9Frame,text='Dispatch',width=15,command=dispatch)
query9Button.grid(column=1,row=1,columnspan=3)



# ------------------------------------------------------------------------------------------------------------------------------------
# final 2 tests

def reportShopOrder():
  try:
        global currentTable
        
        if currentTable is None:
            clear_table(shopOrderReport)
            shopOrderReport.grid(row=3,column=18,sticky='ne')
            cur.execute('SELECT * FROM public.ShopOrder;')
            wait = cur.fetchall()

            for row in wait:
                shopOrderReport.insert(parent='',index=0, values=row)
            shopOrderReport.pack(expand=True,fill='both')
            currentTable = shopOrderReport
        else:
            currentTable.pack_forget()
            currentTable = None

  except Exception as e:
        conn.rollback()
        messagebox.showerror("Unable to show Report.",e)



shopOrderReport = ttk.Treeview(rightFrame,columns=('soid','od','sid','srid','status'),show='headings')
shopOrderReport.column("# 1",anchor='e',width=80)
shopOrderReport.column("# 2",anchor='e',width=80)
shopOrderReport.column("# 3",anchor='e',width=80)
shopOrderReport.column("# 4",anchor='e',width=80)
shopOrderReport.column("# 5",anchor='e',width=80)



shopOrderReport.heading('soid',text = 'Shop Order ID')
shopOrderReport.heading('od',text = 'Order Date')
shopOrderReport.heading('sid',text = 'Shop ID')
shopOrderReport.heading('srid',text = 'Sales Rep ID')
shopOrderReport.heading('status',text = 'Status')



soReportButton = tk.Button(finalqueryFrame,text='Shop Order Report',height=3,width=15,command=reportShopOrder)
soReportButton.grid(column=1,row=25,columnspan=2)





def finalQuery():
   try:
        global currentTable
        
        if currentTable is None:
            clear_table(CategoryReport)
            CategoryReport.grid(row=3,column=18,sticky='ne')
            cur.execute("Select 'Book'as CNAME, count(*) from Book UNION Select 'Category' as CNAME, count(*) from Category UNION select 'Orderline'as CNAME, count(*)from OrderLine UNION Select 'SalesRep'as CNAME, count(*) from SalesRep UNION select 'Shop'as CNAME, count(*) from Shop UNION select 'ShopOrder'as CNAME, count(*)from ShopOrder order by CNAME;")
            wait = cur.fetchall()

            for row in wait:
                CategoryReport.insert(parent='',index=0, values=row)

            CategoryReport.pack(expand=True,fill='both')
            currentTable = CategoryReport
        else:
            currentTable.pack_forget()
            currentTable = None

   except Exception as e:
        conn.rollback()
        messagebox.showerror("Unable to show Report.",e)


CategoryReport = ttk.Treeview(rightFrame,columns=('cid','name'),show='headings')
CategoryReport.column("# 1",anchor='e',width=80)
CategoryReport.column("# 2",anchor='e',width=80)




CategoryReport.heading('cid',text = 'CNAME')
CategoryReport.heading('name',text = 'Count')

catReportButton = tk.Button(finalqueryFrame,text='CNAME Report',height=3,width=15,command=finalQuery)
catReportButton.grid(column=3,row=25,columnspan=4)


root.mainloop()


