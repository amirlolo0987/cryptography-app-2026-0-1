from stegano import lsb
import streamlit as st
from PIL import Image

st.set_page_config(page_title='SteganoGraphy Project')

option=st.sidebar.selectbox('select option',('Hide Text' , 'Reveal Text'))

if option=='Hide Text':
    uppoad_file=st.file_uploader('Upload Your Picture',type=['jpg','jpeg','png'])
    secret_msg=st.text_area('Enter Your Text For hiding in picture')
    if  st.button('Save New image'):
        if uppoad_file and secret_msg:
            image=Image.open(uppoad_file)
            secret_image =lsb.hide(image,secret_msg)
            output_image='./secret.png'
            secret_image.save(output_image)
            st.success('Your new Image Saved')
        with open('./secret.png','rb') as file:
            st.download_button(label='Download New Image',file_name='secret.png',mime='image/png',data=file)
elif option=='Reveal Text':
    secret_file=st.file_uploader('select your secret image')
    if secret_file is not None:
        new_image=Image.open(secret_file)
        message=lsb.reveal(new_image)
        if st.button('reveal'):
            if message is not None:
                    st.write(message)
                    st.success('Your message reval successful')
            else:
                    st.error('Your input image not correct')