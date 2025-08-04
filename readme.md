# R.I.P

因为浏览器中传感器精度实在太低了，项目终止

Because of the low quality of the sensor, the ambitious project is taken down.

# MotionTracer\[ :construction: WIP] - To trace and visualize your motion without GPS.

This can be served on an custom https server or Github Pages and used on an device that support `DeviceMotionEvent` and `DeviceOrientationEvent`, and even usable offline when Service Worker registered or installed like an app when PWA (Prograss Web Application) is supported.

> This application is still Work in Place and may have some features unfinished currently.

## Structure explain

```
/(root)
|
|- server.py          | A simple https server using flask.
|- cert
|  |
|  |- cert.pem        \ Self-signed cert and key used for SSL.
|  |- key.pem         / (need to be generate and keep the key secert!)
|
|- static             | Folder that contain the true app.
   |
   |- index.html      | Main page
   |- sw.js           | Service Worker
   |- manifest.json   | Declare of PWA
   |- three           | Folder that contain three.js
   |  |
   |  |- ...
   |
   |- experiment      | Folder that hold some test page while developing.
   |
   |- asset           | Folder that home for font and etc.
      |
      |- ...
```

## How to use

### 1: Self-host

Clone this repo and use the simple server or anything you like.

But before starting the server, you should generate an cert for the server.
You can have this done using `openssl` via command like the one listed below:

```shell
openssl req -x509 -newkey rsa:4096 -nodes -out cert.pem -keyout key.pem -days 365
```

Then start the server and use your phone to connect to the website then you can enjoy your jounery!

Once the Service Worker registered properly on your phone's broswer you can shut down the server and use the app fully offline.

### 2: Github Pages

Checkout the `gh-pages` branch and make it on Github Pages. I'll do that once there is a version that contains most basic functions.

## Credit

[three.js](https://github.com/mrdoob/three.js) for the render part.

[LxgwWenkaiGB](https://github.com/lxgw/LxgwWenkaiGB) for the font and [facetype.js](https://gero3.github.io/facetype.js/) for the convertor.
