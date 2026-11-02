# ---------------------------------------------
# Multi-stage Dockerfile for the Nginx frontend
# ---------------------------------------------
# A multi-stage build uses more than one FROM line.
# Each FROM starts a new "stage". Only the LAST stage becomes the final image,
# so anything left behind in earlier stages does not bloat the final image.

# ===== Stage 1: "builder" =====
# Gather and prepare the files in a throwaway container.
FROM alpine:3.20 AS builder

WORKDIR /build

# Copy our two files into the builder stage
COPY index.html .
COPY nginx.conf .

# (Example "build" step) - make sure both files exist and are not empty.
# In a real project this is where you'd run npm build, minify files, etc.
RUN test -s index.html && test -s nginx.conf && echo "Files are ready"


# ===== Stage 2: final Nginx image =====
FROM nginx:alpine

# Remove the default Nginx config so it doesn't clash with ours
RUN rm /etc/nginx/conf.d/default.conf

# Copy ONLY the finished files from the builder stage
COPY --from=builder /build/nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=builder /build/index.html /usr/share/nginx/html/index.html

# Nginx listens on port 80
EXPOSE 80

# Run Nginx in the foreground (so the container keeps running)
CMD ["nginx", "-g", "daemon off;"]

