document.getElementById('file_upload').addEventListener('change', function(event) {
    const file = event.target.files[0];
    const preview = document.getElementById('profile_img'); // your profile image element

    if (file) {
        preview.src = URL.createObjectURL(file); // show preview immediately
        preview.style.display = "block";        // ensure it’s visible
    } else {
        preview.src = "{% if current_user.profile_photo %}{{ url_for('static', filename='images/' ~ current_user.profile_photo) }}{% else %}https://cdn-icons-png.flaticon.com/512/848/848006.png{% endif %}";
    }
});