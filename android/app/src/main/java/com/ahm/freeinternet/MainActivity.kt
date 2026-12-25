package com.ahm.freeinternet

import android.app.Activity
import android.content.Intent
import android.graphics.Color
import android.graphics.Typeface
import android.net.Uri
import android.os.Bundle
import android.view.ViewGroup
import android.widget.Button
import android.widget.LinearLayout
import android.widget.ScrollView
import android.widget.TextView

class MainActivity : Activity() {
    private val bg = Color.rgb(6, 11, 20)
    private val panel = Color.rgb(13, 23, 38)
    private val blue = Color.rgb(22, 165, 250)
    private val white = Color.rgb(234, 244, 255)
    private val muted = Color.rgb(145, 167, 189)

    private fun text(value: String, size: Float, color: Int, bold: Boolean = false): TextView =
        TextView(this).apply {
            text = value
            textSize = size
            setTextColor(color)
            if (bold) setTypeface(typeface, Typeface.BOLD)
            setPadding(0, 8, 0, 8)
        }

    private fun open(url: String) {
        startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(url)))
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val content = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(22, 28, 22, 28)
            setBackgroundColor(bg)
        }
        val scroll = ScrollView(this).apply {
            addView(content)
            setBackgroundColor(bg)
        }

        content.addView(text("AHM", 16f, blue, true))
        content.addView(text("AHM FREE INTERNET", 27f, white, true))
        content.addView(text("شبکه داوطلبانه اشتراک اینترنت", 16f, muted))
        content.addView(card(
            "وضعیت نسخه 0.2.0",
            "این نسخه همراه اندرویدی و راهنمای پروژه است. داشبورد ویندوز اکنون پایش ضربان Gateway و بررسی آمادگی ابزار WireGuard را دارد؛ این برنامه اندروید هنوز گره VPN یا کلاینت دریافت اینترنت نیست."
        ))
        content.addView(card(
            "وضعیت انتقال اینترنت",
            "تونل امن، هماهنگ‌کننده عمومی و مسیریابی ترافیک هنوز فعال نشده‌اند. برای اینترنت واقعی به Gateway دارای اتصال مجاز، سرویس هماهنگ‌کننده امن با TLS، تنظیم WireGuard و سیاست دسترسی نیاز است. شبکه از هیچ اینترنت رایگان تولید نمی‌کند."
        ))
        content.addView(card(
            "ایمنی و حریم خصوصی",
            "هیچ اتصال یا اینترنتی را بدون اجازه مالک به اشتراک نگذارید. نسخه فعلی داشبورد فقط روی همان رایانه و نشانی 127.0.0.1 کار می‌کند؛ آن را با Port Forwarding در اینترنت منتشر نکنید. اطلاعات ورود Wi-Fi یا اپراتور را در برنامه وارد نکنید."
        ))

        val repoButton = Button(this).apply {
            text = "مشاهده سورس و راهنما در GitHub"
            setOnClickListener { open("https://github.com/amirhossin1395/AHM-Free-Internet") }
        }
        content.addView(repoButton, matchWrap())
        val releaseButton = Button(this).apply {
            text = "بررسی نسخه‌های منتشرشده"
            setOnClickListener { open("https://github.com/amirhossin1395/AHM-Free-Internet/releases") }
        }
        content.addView(releaseButton, matchWrap())
        content.addView(text("Copyright © 2026 AHM — C-2026", 12f, muted))
        setContentView(scroll)
    }

    private fun card(title: String, body: String): LinearLayout =
        LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(16, 12, 16, 12)
            setBackgroundColor(panel)
            val heading = text(title, 17f, blue, true)
            val detail = text(body, 14f, white)
            detail.setLineSpacing(3f, 1.0f)
            addView(heading)
            addView(detail)
            val params = LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT
            )
            params.setMargins(0, 14, 0, 0)
            layoutParams = params
        }

    private fun matchWrap() = LinearLayout.LayoutParams(
        ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT
    ).apply { setMargins(0, 12, 0, 0) }
}
