import express from "express";
import dotenv from "dotenv";
import multer from "multer";
import { S3Client,PutObjectCommand } from "@aws-sdk/client-s3";
dotenv.config();
const app=express();
const upload=multer();
const allowedTypes=['image/jpeg', 'image/png', 'application/pdf']
const MAX_LIMIT=5*1024*1024;
app.use(express.json());

const s3= new S3Client({
    region:process.env.REGION,
    credentials:{
        accessKeyId:process.env.ACCESS_KEY,
        secretAccessKey:process.env.SECRET_KEY
    }
})



const validateFile=(req,res,next)=>{
    if(!req.file){
        return res.status(400).json({
            "message":"Upload file"
        })
    }
   
    if(!allowedTypes.includes(req.file.mimetype)){
        return res.status(400).json({
            "message":"mismatch file type"
        })
    }

    if(req.file.size> MAX_LIMIT){
         return res.status(400).json({
            "message":" file size error should be <5mb"
        })
    }
    next();
}
app.get("/",(req,res)=>{
    return res.status(200).json({
        "status":"true",
        "message":"ping pong"
    })
})

app.post("/fileUpload",upload.single('myFile'),validateFile,async (req,res)=>{
    try{
        const key = `${Date.now()}-${req.file.originalname}`;
        const url = `https://${process.env.AWS_BUCKET_NAME}.s3.${process.env.REGION}.amazonaws.com/${key}`;
        const command= new PutObjectCommand({
    Bucket:process.env.AWS_BUCKET_NAME,
    Key:key,
    Body:req.file.buffer,
    ContentType:req.file.mimetype
})
    await s3.send(command);
     return res.status(200).json({
        message: "File uploaded",
        key,
        url,
      });

    }catch(error){
        console.log("error occured");
         return res.status(500).json({
        message:"error in uploading file"
        })
    }

})

app.listen(process.env.PORT || 3000,()=>{
    console.log(`Server is running on Port:${process.env.PORT || 3000}`)
})