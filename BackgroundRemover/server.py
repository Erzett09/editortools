from rembg import remove;
from flask import Flask, render_template,request,send_file
from PIL import Image
import os

app = Flask(__name__,template_folder='pages',static_folder='public');

@app.get('/')
def home() :
    return render_template('index.html')

UPLOAD_FOLDERS = 'uploads'
OUTPUT_FOLDERS = 'results'

os.makedirs(UPLOAD_FOLDERS,exist_ok=True)
os.makedirs(OUTPUT_FOLDERS,exist_ok=True)

@app.route('/post-image',methods=['GET'])
def post() :
    return render_template('image_post.html')

@app.route('/remove-bg',methods=['POST'])
def remove_bg() :
    file = request.files['images']
    filename = os.path.splitext(file.filename)[0]
    input_path = os.path.join(UPLOAD_FOLDERS,file.filename)
    output_path = os.path.join(OUTPUT_FOLDERS,f"no_bg_{filename}.png")
    
    file.save(input_path)
    
    with open(input_path,'rb') as input_file :
        input_data = input_file.read()
    output_data = remove(input_data)
    
    with open(output_path,'wb') as output_file:
        output_file.write(output_data)
    
    return {
        "success" : True,
        'result' : output_path
    }
    
@app.route('/download')
def download() :
    path = request.args.get('file')
    return send_file(path,as_attachment=True)


if __name__ == '__main__' :
    app.run(debug=True)