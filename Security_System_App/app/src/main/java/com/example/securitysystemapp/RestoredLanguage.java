package com.example.securitysystemapp;

import android.app.Activity;
import android.app.LocaleManager;
import android.os.Build;
import android.os.LocaleList;

import androidx.annotation.RequiresApi;

import java.util.Locale;

/**
 * From Android 13 on the system keeps a screen in the recent apps together with its language. When the language of the
 * app is changed in the phone's settings while the process is gone, the screen comes back in the previous one. Setting
 * the same choice again makes Android correct it.
 */
public final class RestoredLanguage {
    /** Once per process: afterwards Android changes the language by itself, and the screen must not restart in a loop. */
    private static boolean checked = false;

    private RestoredLanguage() {}

    public static void correct(Activity screen) {
        if (checked || Build.VERSION.SDK_INT < Build.VERSION_CODES.TIRAMISU) return;
        checked = true;
        LocaleManager manager = screen.getSystemService(LocaleManager.class);
        LocaleList own = manager.getApplicationLocales();
        Locale expected = (own.isEmpty() ? manager.getSystemLocales() : own).get(0);
        if (outdated(screen.getResources().getConfiguration().getLocales().get(0), expected)) manager.setApplicationLocales(own);
    }

    /** Whether the screen is in another language than the chosen one or, without a choice, than the phone. */
    @RequiresApi(Build.VERSION_CODES.O)
    static boolean outdated(Locale screen, Locale expected) {
        return screen != null && expected != null && !screen.stripExtensions().equals(expected.stripExtensions());
    }
}
