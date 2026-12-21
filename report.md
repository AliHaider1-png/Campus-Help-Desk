# Campus Help Desk - Lab Report

## 1. Design and Justification

I designed a single-page website using HTML and CSS.
The website provides information about common computer
problems and explains how students can report an issue.

I selected a blue and teal color scheme for readability.
Separate cards organize hardware, software and network
problems. An external stylesheet improves maintainability.

## 2. HTTP Requests and Browser Evidence

### HTTP 200 OK

![Successful Request](screenshots/network200.jpg)

The server successfully received the request and returned
the requested resource.

### HTTP 404 Not Found

![Missing Resource](screenshots/network404.jpg)

I intentionally requested a nonexistent file named
missing.png. The server returned a 404 response because
the requested resource was unavailable.

The 404 response confirms that the server was running
and able to receive and respond to HTTP requests.