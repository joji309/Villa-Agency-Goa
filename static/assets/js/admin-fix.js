document.addEventListener('DOMContentLoaded', function(){
    try {
        var logoutAnchors = document.querySelectorAll('#user-tools a[href="#"], .user-tools a[href="#"], a.dropdown-toggle[href="#"]');
        logoutAnchors.forEach(function(a){
            a.setAttribute('href', '/admin/logout/');
        });
    } catch (e) { console.error(e); }
});
