import uiautomator2 as u2


d = u2.connect('0H73A24I221012D8')  
xml = d.dump_hierarchy()

with open("screen.xml", "w", encoding="utf-8") as f:
    f.write(xml)

print("✅ UI XML saved as screen.xml")
# d(resourceId="com.android.chrome:id/signin_fre_dismiss_button").click()
# d(resourceId="com.android.chrome:id/no_button").click()
# d(resourceId="com.android.chrome:id/more_button").click()
d(resourceId="com.android.chrome:id/ack_button").click()
