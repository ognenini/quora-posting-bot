from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from time import sleep
import getpass
from selenium.webdriver.common.by import By

DELAY = 5
DRIVERPATH = "chromedriver.exe"
def main():
    print("Facebook Login")
    user_name = input("Email or Phone:")
    password = getpass.getpass()

    driver = webdriver.Chrome(executable_path=DRIVERPATH)
    driver.get("https://www.facebook.com")
    element = driver.find_element(By.ID, "email")
    element.send_keys(user_name)

    element = driver.find_element(By.ID, "pass")
    try:
        element.send_keys(password)
        element.send_keys(Keys.RETURN)
    except:
        print("User/Password not accepted, User/Password might be wrong.")
    else:
        print("Inserted User & Password!")

    sleep(DELAY)

    try:
        driver.get("https://www.quora.com")
    except:
        print("Can't Go to Quora. Quora might be Down.")
    else:
        print("Went to Quora!")
    
    sleep(DELAY)

    try:
        contElement = driver.find_element(By.XPATH, '/html/body/div[2]/div[2]/div/div/div/div/div[2]/div[1]/div[2]/div[2]/div/div')
        contElement.click()
        print("Logged in with Facebook")
    except:
        print("I got automatically logged-in")

    with open("Question.txt", "r") as f:
        lines = f.readlines()
        for question in lines:

            sleep(DELAY)
            buttonElement = driver.find_element(By.XPATH, "//button[@aria-label='Add question']")
            buttonElement.click()

            sleep(DELAY)
            text = 'Start your question with "What", "How", "Why", etc.'
            inputElement = driver.find_element(By.XPATH, "//textarea[@placeholder='Start your question with \"What\", \"How\", \"Why\", etc.']" )
            print("Found input box")

            
            try:
                inputElement.send_keys(question)
                print("Pasted question")
                #inputElement.send_keys(Keys.RETURN)
                #print("Pressed ENTER")
                sendElement = driver.find_element(By.CSS_SELECTOR, "#root > div:nth-child(2) > div > div > div > div > div.q-flex.ModalContainerInternal___StyledFlex-s8es4q-2.gXhqYs.modal_content_inner.qu-flexDirection--column.qu-bg--white.qu-overflowY--auto.qu-borderAll.qu-alignSelf--center > div > div > div.q-flex.qu-flexDirection--column.qu-overflowY--auto > div.q-sticky.qu-bg--white.qu-borderTop > div > div.q-flex.qu-justifyContent--flex-end.qu-alignItems--center > button.q-click-wrapper.qu-active--textDecoration--none.qu-focus--textDecoration--none.ClickWrapper___StyledClickWrapperBox-zoqi4f-0.iyYUZT.base___StyledClickWrapper-lx6eke-1.cCiFZD.puppeteer_test_modal_submit.qu-borderRadius--pill.qu-alignItems--center.qu-justifyContent--center.qu-whiteSpace--nowrap.qu-userSelect--none.qu-display--inline-flex.qu-bg--blue.qu-tapHighlight--white.qu-textAlign--center.qu-cursor--pointer.qu-hover--textDecoration--none")
                sendElement.click()
                print("Pressed Send Question")
                sleep(DELAY)
                
                try:
                    stupidElement = driver.find_element(By.CSS_SELECTOR, "#root > div:nth-child(2) > div:nth-child(2) > div > div > div > div.q-flex.ModalContainerInternal___StyledFlex-s8es4q-2.gXhqYs.modal_content_inner.qu-flexDirection--column.qu-bg--white.qu-overflowY--auto.qu-borderAll.qu-alignSelf--center > div > div > div.q-flex.qu-flexDirection--column.qu-overflowY--auto > div.q-sticky.qu-bg--white.qu-borderTop > div > div > button")
                    stupidElement2 = stupidElement.find_element(By.XPATH, "./child::*").find_element(By.XPATH, "./child::*").find_element(By.XPATH, "./child::*")
                    if "View question" in stupidElement2.text:
                        print("Question was already asked!")
                        driver.refresh()
                        continue
                    stupidElement.click()
                    print("Used Suggestion")
                except Exception as e:
                    print(e)
                sleep(DELAY)

                try:
                    alreadyElement = driver.find_element(By.CSS_SELECTOR, "#root > div:nth-child(2) > div:nth-child(3) > div > div > div > div.q-flex.ModalContainerInternal___StyledFlex-s8es4q-2.gXhqYs.modal_content_inner.qu-flexDirection--column.qu-bg--white.qu-overflowY--auto.qu-borderAll.qu-alignSelf--center > div > div > div.q-relative > div.q-box.qu-px--medium.qu-pb--small")
                    if "already asked" in alreadyElement.text:
                        print("Question was already asked!")
                        continue
                except Exception as e:
                    pass
                
                sleep(DELAY)
                try:
                    doneTopic = driver.find_element(By.CSS_SELECTOR, "#root > div:nth-child(2) > div:nth-child(3) > div > div > div > div.q-flex.ModalContainerInternal___StyledFlex-s8es4q-2.gXhqYs.modal_content_inner.qu-flexDirection--column.qu-bg--white.qu-overflowY--auto.qu-borderAll.qu-alignSelf--center > div > div > div.q-flex.qu-flexDirection--column.qu-overflowY--auto > div.q-sticky.qu-bg--white.qu-borderTop > div > div > button")
                    doneTopic.click()
                    sleep(DELAY)
                except Exception as e:
                    print(e)
                try:
                    confirmTopic = driver.find_element(By.CSS_SELECTOR, "#root > div.q-flex.qu-justifyContent--center.qu-alignItems--center > div.CssComponent-sc-1oskqb9-0.cyTktB > div > div.q-flex.qu-p--medium.qu-justifyContent--flex-end.qu-flexWrap--wrap.qu-flexDirection--row.qu-mr--n_small > div:nth-child(2) > button")
                    confirmTopic.click()
                    sleep(DELAY)
                except Exception as e:
                    print(e)

                circles = driver.find_elements_by_xpath('//circle')
                i = 0
                print(circles)
                for circle in circles:
                    circle.click()
                    if (i==24):
                        break
                    i += 1
                    sleep(DELAY)
                
                #xElement = driver.find_element(By.XPATH, '/html/body/div[2]/div[2]/div[12]/div/div/div/div[2]/div/div/div[2]/div[2]/div/div/div/button')
                #xElement.click()
                driver.refresh()
                print("Moving to next question")
            except Exception as e:
                #print("Question not asked. Something Broke.")
                print(e)
            else:
                print("Question Asked!")

    sleep(DELAY)
    print("All done! Closing web driver...")
    driver.close()


if __name__ == "__main__":
    main()
